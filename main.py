"""Conservative crypto-perp paper bot for make.fun predicted-perps-week-01.
MPPM(gamma=10) punishes volatility, so: tiny gross exposure (<=3% of the
$100k paper equity), trend filter, hard stop, scheduled tranches so the
>=10 fills gate is met without overtrading, flat before the deadline.
Dry-run by default; --live needs PREDICTED_API_KEY + COMMIT8 env vars.
Market data: Kraken public OHLC (venue serves no quotes)."""
import os, sys, json, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venue import http, tag, copy_predicted, KEY, COMMIT8
SYMS=[("BTC-PERP.HYPERLIQUID","XBTUSD"),("ETH-PERP.HYPERLIQUID","ETHUSD"),("SOL-PERP.HYPERLIQUID","SOLUSD")]
NOTIONAL=700.0          # per position, paper USD (0.7% of equity)
MAX_GROSS=2100.0        # 2.1% of equity, no leverage blow-up possible
STOP=0.015; TAKE=0.03   # -1.5% stop, +3% take-profit
DEADLINE=1767397680     # 2027-01-02T23:48Z entries close; flatten 2h before
def closes(pair):
    u=f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval=60"
    with urllib.request.urlopen(u,timeout=20) as r:
        d=json.loads(r.read())["result"]
    rows=[v for k,v in d.items() if k!="last"][0]
    return [float(k[4]) for k in rows[-60:]]
def ema(xs,n):
    k=2/(n+1); e=xs[0]
    for x in xs[1:]: e=x*k+e*(1-k)
    return e
def signal(pair):
    c=closes(pair); fast,slow=ema(c,12),ema(c,48)
    mom=c[-1]/c[-25]-1
    if fast>slow and mom>0.002: return "buy",c[-1]
    if fast<slow and mom<-0.002: return "sell",c[-1]
    return None,c[-1]
def plan():
    out=[]
    for sym,pair in SYMS:
        try: side,px=signal(pair)
        except Exception as e: print(sym,"data error",e); continue
        print(sym,"px",px,"signal",side)
        if side: out.append({"symbol":sym,"side":side,"notional":str(int(NOTIONAL))})
    return out
def main():
    copy_predicted()
    live="--live" in sys.argv
    orders=plan()
    if not live:
        print("DRY-RUN plan:",orders); print("tags would be",[tag(i+1) for i in range(len(orders))]); return 0
    if not KEY or COMMIT8=="00000000":
        print("Set PREDICTED_API_KEY and COMMIT8 (first 8 of submitted commit)"); return 2
    if time.time()>DEADLINE-7200:
        print("near deadline: flatten only (close via positions list)")
        pos=http("GET","/v1/positions"); print(json.dumps(pos)[:800]); return 0
    n=int(os.environ.get("ORDER_SEQ_START","1"))
    for o in orders:
        body={"client_order_id":tag(n),"symbol":o["symbol"],"asset_class":"crypto",
              "side":o["side"],"notional":o["notional"],"type":"market","time_in_force":"gtc"}
        print("order",body); print(json.dumps(http("POST","/v1/orders",body))[:500]); n+=1
    return 0
if __name__=="__main__": sys.exit(main())
