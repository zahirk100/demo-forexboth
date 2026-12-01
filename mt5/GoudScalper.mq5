//+------------------------------------------------------------------+
//|                                                  GoudScalper.mq5 |
//|  Trendvolgende scalper voor XAUUSD (werkt op elk symbool).        |
//|  Eerst testen in de Strategy Tester en op een DEMO-account!       |
//|                                                                  |
//|  Logica:                                                         |
//|   1. Trend bepalen op een hogere timeframe (EMA snel vs traag).   |
//|   2. Instap op de lage timeframe na een terugval naar de EMA:     |
//|      vorige candle sloot aan de "verkeerde" kant, laatste candle  |
//|      sluit weer mee met de trend.                                 |
//|   3. RSI-filter, spread-filter, handelsuren, max. posities en     |
//|      minimale afstand tussen instappen.                           |
//|   4. Vaste of ATR-gebaseerde stop-loss / take-profit.             |
//|   5. Dagelijkse verlieslimiet: alles dicht en stoppen tot morgen. |
//+------------------------------------------------------------------+
#property copyright "PaperBot"
#property version   "1.00"

#include <Trade\Trade.mqh>

//--- Strategie
input group "Strategie"
input ENUM_TIMEFRAMES InpTrendTF     = PERIOD_M15; // Timeframe voor de trend
input int             InpTrendFast   = 20;         // Trend: snelle EMA
input int             InpTrendSlow   = 50;         // Trend: trage EMA
input ENUM_TIMEFRAMES InpEntryTF     = PERIOD_M1;  // Timeframe voor instap
input int             InpEntryEMA    = 20;         // Instap: EMA voor terugval
input int             InpRSIPeriod   = 14;         // RSI-periode (instap-TF)
input double          InpRSIMaxBuy   = 70;         // Niet kopen boven deze RSI
input double          InpRSIMinSell  = 30;         // Niet verkopen onder deze RSI
input bool            InpAllowBuy    = true;       // Long (kopen) toestaan
input bool            InpAllowSell   = true;       // Short (verkopen) toestaan

//--- Stop-loss / take-profit
input group "Stop-loss en take-profit"
input bool   InpUseATR   = true;   // ATR gebruiken (anders vaste afstand)
input int    InpATRPeriod= 14;     // ATR-periode (instap-TF)
input double InpSLATR    = 1.5;    // SL = ATR x dit getal
input double InpTPATR    = 2.0;    // TP = ATR x dit getal
input double InpSLPrice  = 6.0;    // Vaste SL-afstand in prijs (bv. 6.0 = $6 bij goud)
input double InpTPPrice  = 9.0;    // Vaste TP-afstand in prijs

//--- Positiegrootte en risico
input group "Positiegrootte en risico"
input double InpLots          = 0.01; // Vaste lotgrootte (als risico% = 0)
input double InpRiskPercent   = 0.0;  // Risico per trade in % van saldo (0 = vaste lots)
input int    InpMaxPositions  = 3;    // Max. gelijktijdige posities van deze EA
input double InpMinDistance   = 1.0;  // Min. prijsafstand tussen instappen (zelfde richting)
input double InpMaxDailyLoss  = 3.0;  // Max. dagverlies in % (0 = uit)
input int    InpMaxSpreadPts  = 50;   // Max. spread in points om te handelen

//--- Handelsuren (servertijd van je broker)
input group "Handelsuren"
input int  InpStartHour = 8;   // Begin (uur, servertijd)
input int  InpEndHour   = 20;  // Einde (uur, servertijd)

//--- Overig
input group "Overig"
input long InpMagic     = 240601; // Magic number (uniek per EA)
input int  InpSlippage  = 20;     // Max. slippage in points

CTrade   trade;
int      hFast = INVALID_HANDLE, hSlow = INVALID_HANDLE, hEntry = INVALID_HANDLE, hRSI = INVALID_HANDLE, hATR = INVALID_HANDLE;
datetime lastBar   = 0;
int      dayOfYear = -1;
double   dayStartEquity = 0;
bool     blockedToday   = false;

//+------------------------------------------------------------------+
int OnInit()
{
   if(InpTrendFast >= InpTrendSlow) { Print("Snelle EMA moet kleiner zijn dan trage EMA"); return INIT_PARAMETERS_INCORRECT; }
   hFast  = iMA(_Symbol, InpTrendTF, InpTrendFast, 0, MODE_EMA, PRICE_CLOSE);
   hSlow  = iMA(_Symbol, InpTrendTF, InpTrendSlow, 0, MODE_EMA, PRICE_CLOSE);
   hEntry = iMA(_Symbol, InpEntryTF, InpEntryEMA, 0, MODE_EMA, PRICE_CLOSE);
   hRSI   = iRSI(_Symbol, InpEntryTF, InpRSIPeriod, PRICE_CLOSE);
   hATR   = iATR(_Symbol, InpEntryTF, InpATRPeriod);
   if(hFast == INVALID_HANDLE || hSlow == INVALID_HANDLE || hEntry == INVALID_HANDLE || hRSI == INVALID_HANDLE || hATR == INVALID_HANDLE)
   { Print("Indicatoren konden niet geladen worden"); return INIT_FAILED; }

   trade.SetExpertMagicNumber(InpMagic);
   trade.SetDeviationInPoints(InpSlippage);
   trade.SetTypeFillingBySymbol(_Symbol);
   return INIT_SUCCEEDED;
}

void OnDeinit(const int reason)
{
   IndicatorRelease(hFast); IndicatorRelease(hSlow); IndicatorRelease(hEntry);
   IndicatorRelease(hRSI);  IndicatorRelease(hATR);
   Comment("");
}

//+------------------------------------------------------------------+
//| Hulpfuncties                                                     |
//+------------------------------------------------------------------+
double Buf(int handle, int shift)
{
   double v[1];
   if(CopyBuffer(handle, 0, shift, 1, v) != 1) return EMPTY_VALUE;
   return v[0];
}

int CountPositions(int &buys, int &sells)
{
   buys = 0; sells = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      if(PositionGetSymbol(i) != _Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      if(PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY) buys++; else sells++;
   }
   return buys + sells;
}

// Is er al een positie in dezelfde richting dichter bij dan InpMinDistance?
bool TooClose(ENUM_POSITION_TYPE type, double price)
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      if(PositionGetSymbol(i) != _Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      if((ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE) != type) continue;
      if(MathAbs(PositionGetDouble(POSITION_PRICE_OPEN) - price) < InpMinDistance) return true;
   }
   return false;
}

void CloseAll()
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      trade.PositionClose(ticket);
   }
}

double LotsFor(double slDistance)
{
   double minLot = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double maxLot = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double step   = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double lots   = InpLots;
   if(InpRiskPercent > 0 && slDistance > 0)
   {
      double tickValue = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
      double tickSize  = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
      if(tickValue > 0 && tickSize > 0)
      {
         double lossPerLot = slDistance / tickSize * tickValue;
         double riskMoney  = AccountInfoDouble(ACCOUNT_BALANCE) * InpRiskPercent / 100.0;
         lots = riskMoney / lossPerLot;
      }
   }
   lots = MathFloor(lots / step) * step;
   return MathMax(minLot, MathMin(maxLot, lots));
}

bool InSession()
{
   MqlDateTime t; TimeToStruct(TimeCurrent(), t);
   if(InpStartHour <= InpEndHour) return t.hour >= InpStartHour && t.hour < InpEndHour;
   return t.hour >= InpStartHour || t.hour < InpEndHour; // sessie over middernacht
}

// Dagelijkse verlieslimiet bijhouden. Geeft true als er vandaag niet meer gehandeld mag worden.
bool DailyLimitHit()
{
   MqlDateTime t; TimeToStruct(TimeCurrent(), t);
   if(t.day_of_year != dayOfYear)
   {
      dayOfYear = t.day_of_year;
      dayStartEquity = AccountInfoDouble(ACCOUNT_EQUITY);
      blockedToday = false;
   }
   if(blockedToday) return true;
   if(InpMaxDailyLoss > 0 && dayStartEquity > 0 &&
      AccountInfoDouble(ACCOUNT_EQUITY) <= dayStartEquity * (1.0 - InpMaxDailyLoss / 100.0))
   {
      Print("Dagelijkse verlieslimiet bereikt: alle posities dicht, stoppen tot morgen.");
      CloseAll();
      blockedToday = true;
   }
   return blockedToday;
}

//+------------------------------------------------------------------+
void OnTick()
{
   if(DailyLimitHit()) { Comment("GoudScalper: dagelijkse verlieslimiet bereikt — wacht tot morgen"); return; }

   // Alleen beslissen bij een nieuwe candle op de instap-timeframe
   datetime bar = iTime(_Symbol, InpEntryTF, 0);
   if(bar == 0 || bar == lastBar) return;
   lastBar = bar;

   double fast = Buf(hFast, 1), slow = Buf(hSlow, 1);
   double ema1 = Buf(hEntry, 1), ema2 = Buf(hEntry, 2);
   double rsi  = Buf(hRSI, 1),  atr  = Buf(hATR, 1);
   double c1 = iClose(_Symbol, InpEntryTF, 1), c2 = iClose(_Symbol, InpEntryTF, 2);
   if(fast == EMPTY_VALUE || slow == EMPTY_VALUE || ema1 == EMPTY_VALUE || ema2 == EMPTY_VALUE ||
      rsi == EMPTY_VALUE || atr == EMPTY_VALUE || c1 == 0 || c2 == 0) return;

   int buys, sells;
   int open = CountPositions(buys, sells);
   long spread = SymbolInfoInteger(_Symbol, SYMBOL_SPREAD);
   string trend = fast > slow ? "omhoog" : fast < slow ? "omlaag" : "vlak";
   Comment(StringFormat("GoudScalper | trend %s | RSI %.1f | ATR %.2f | spread %d pts | posities %d/%d",
                        trend, rsi, atr, spread, open, InpMaxPositions));

   if(!InSession()) return;
   if(spread > InpMaxSpreadPts) return;
   if(open >= InpMaxPositions) return;

   double slDist = InpUseATR ? atr * InpSLATR : InpSLPrice;
   double tpDist = InpUseATR ? atr * InpTPATR : InpTPPrice;
   double minStop = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) * _Point;
   if(slDist <= minStop || tpDist <= minStop) return;

   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double lots = LotsFor(slDist);

   // Long: trend omhoog, vorige candle onder de EMA, laatste weer erboven
   bool buySignal  = InpAllowBuy  && fast > slow && c2 < ema2 && c1 > ema1 && rsi < InpRSIMaxBuy;
   // Short: trend omlaag, vorige candle boven de EMA, laatste weer eronder
   bool sellSignal = InpAllowSell && fast < slow && c2 > ema2 && c1 < ema1 && rsi > InpRSIMinSell;

   if(buySignal && !TooClose(POSITION_TYPE_BUY, ask))
   {
      double sl = NormalizeDouble(ask - slDist, _Digits), tp = NormalizeDouble(ask + tpDist, _Digits);
      if(!trade.Buy(lots, _Symbol, ask, sl, tp, "GoudScalper long"))
         Print("Koop mislukt: ", trade.ResultRetcode(), " ", trade.ResultRetcodeDescription());
   }
   else if(sellSignal && !TooClose(POSITION_TYPE_SELL, bid))
   {
      double sl = NormalizeDouble(bid + slDist, _Digits), tp = NormalizeDouble(bid - tpDist, _Digits);
      if(!trade.Sell(lots, _Symbol, bid, sl, tp, "GoudScalper short"))
         Print("Verkoop mislukt: ", trade.ResultRetcode(), " ", trade.ResultRetcodeDescription());
   }
}
//+------------------------------------------------------------------+
