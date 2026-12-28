"""Price Alert (one check near the open, one near the close, each trading day; no AI needed).

Checks this week's picks, plus any stocks in data/watchlist.json, against the live price and sends a push/email when:
  - the price is inside the buy zone            -> "BUY ZONE"
  - the price reached the sell target           -> "SELL: target hit"
  - the price fell to the stop loss             -> "SELL: stop hit"
Watchlist stocks marked "holding": true (shares I already own) get the target and stop alerts, plus a buy zone alert if an add zone is set.
Each event is sent once per pick. Near the close it also sends a short summary.

Run:  python scripts/price_alert.py            (only acts inside the open/close windows)
      python scripts/price_alert.py --force    (run now, for testing)
"""
from __future__ import annotations

import csv
import datetime as dt
import sys

from alert_gate import which_session
from common import DATA, load_json, load_strategy, now_ny, save_json
from notify import send
from validate_picks import check_pick

STATE = DATA / "alert_state.json"
LOG = DATA / "alert_log.csv"


def evaluate_pick(p: dict, price: float, already: set) -> list[tuple[str, str, bool]]:
    """Return new events as (event_name, message, urgent)."""
    t = p["ticker"]
    events = []
    if price <= p["stop"] and "stop" not in already:
        events.append(("stop", f"SELL {t}: hit stop loss. Price {price:.2f} <= stop {p['stop']}. If you hold it, consider selling to limit the loss.", True))
    elif price >= p["target"] and "target" not in already:
        events.append(("target", f"SELL {t}: hit target. Price {price:.2f} >= target {p['target']}. If you hold it, consider taking profit.", True))
    elif p.get("entry_low") is not None and p["entry_low"] <= price <= p["entry_high"] and "buy_zone" not in already:
        events.append(("buy_zone", f"BUY ZONE {t}: price {price:.2f} is inside {p['entry_low']}-{p['entry_high']}. Target {p['target']}, stop {p['stop']}.", True))
    return events


def check_holding(w: dict) -> list[str]:
    """Shares I already own need only a stop below a target. A zone to add more is optional."""
    try:
        stop, target = float(w["stop"]), float(w["target"])
    except (KeyError, TypeError, ValueError):
        return ["a holding needs a number for both stop and target"]
    if not 0 < stop < target:
        return [f"levels out of order: need stop {stop} < target {target}"]
    lo, hi = w.get("entry_low"), w.get("entry_high")
    if lo is None and hi is None:
        return []
    try:
        ok = stop < float(lo) <= float(hi) < target
    except (TypeError, ValueError):
        return ["an add zone needs a number for both entry_low and entry_high"]
    return [] if ok else [f"add zone {lo}-{hi} must sit between stop {stop} and target {target}"]


def summary_line(p: dict, price: float) -> str:
    zone = "holding" if p.get("holding") else ""
    if p.get("entry_low") is not None:
        zone += f"{', add' if zone else 'buy'} {p['entry_low']}-{p['entry_high']}"
    return f"{p['ticker']}: {price:.2f} ({zone}, target {p['target']}, stop {p['stop']})"


def watchlist_items(today: str, max_stop_pct: float) -> list[tuple[str, dict]]:
    """Stocks I added by hand. They stay until removed or past 'until'; bad levels are skipped."""
    items = []
    for w in load_json(DATA / "watchlist.json", {}).get("stocks", []):
        if w.get("until", "9999") < today:
            continue
        if w.get("holding"):
            errs = check_holding(w)
        else:
            limit = 100 if w.get("wide_stop_ok") else max_stop_pct  # I accepted a wider stop for this stock
            errs = check_pick({"sector": "watch", "source": "technical", **w}, None, limit)
        if errs:
            print(f"Watchlist {w.get('ticker')} skipped: {'; '.join(errs)}")
            continue
        items.append((f"watch:{w['ticker']}", w))
    return items


def latest_prices(tickers: list[str], today: dt.date) -> dict:
    """Most recent 5-minute price for today. Empty if the market is closed (holiday)."""
    import yfinance as yf

    raw = yf.download(tickers, period="1d", interval="5m", auto_adjust=True,
                      group_by="ticker", progress=False, prepost=False)
    out = {}
    for t in tickers:
        try:
            df = raw[t] if hasattr(raw.columns, "levels") else raw
            close = df["Close"].dropna()
            if len(close) and close.index[-1].tz_convert("America/New_York").date() == today:
                out[t] = float(close.iloc[-1])
        except (KeyError, AttributeError):
            pass
    return out


def main() -> int:
    force = "--force" in sys.argv
    cfg = load_strategy()["alerts"]
    now = now_ny()
    session = which_session(now, cfg) or ("manual" if force else None)
    if session is None:
        print(f"{now:%H:%M} New York time is outside the alert windows. Nothing to do.")
        return 0

    state = load_json(STATE, {"alerted": {}, "last_run": {}})
    run_key = f"{now:%Y-%m-%d}:{session}"
    if not force and state["last_run"].get(session) == f"{now:%Y-%m-%d}":
        print(f"Already ran {run_key}.")
        return 0

    picks = load_json(DATA / "picks.json", {})
    today = f"{now:%Y-%m-%d}"
    active = [(f"{picks['week_of']}:{p['ticker']}", p) for p in picks.get("picks", []) if picks.get("valid_until", "9999") >= today]
    active += watchlist_items(today, load_strategy()["picker"]["max_stop_distance_pct"])
    if not active:
        print("No active picks or watchlist stocks.")
        if session in ("open", "close"):  # nothing to watch, so later tries can skip
            state["last_run"][session] = f"{now:%Y-%m-%d}"
            save_json(STATE, state)
        return 0

    prices = latest_prices(sorted({p["ticker"] for _, p in active}), now.date())
    if not prices:
        print("No prices for today. Market is probably closed (holiday).")
        return 0

    new_log_rows, summary = [], []
    for key, p in active:
        price = prices.get(p["ticker"])
        if price is None:
            continue
        already = set(state["alerted"].get(key, []))
        for name, msg, urgent in evaluate_pick(p, price, already):
            send(f"Trading Agent: {p['ticker']} {name.replace('_', ' ')}", msg, urgent)
            print(msg)
            state["alerted"].setdefault(key, []).append(name)
            new_log_rows.append([now.isoformat(timespec="minutes"), session, p["ticker"], name, round(price, 2), p.get("entry_low", ""), p.get("entry_high", ""), p["target"], p["stop"]])
        summary.append(summary_line(p, price))

    if session == "close" and cfg.get("send_close_summary") and summary:
        send("Trading Agent: closing check", "\n".join(summary))

    LOG.parent.mkdir(parents=True, exist_ok=True)
    new_file = not LOG.exists()
    with LOG.open("a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["time_et", "session", "ticker", "event", "price", "entry_low", "entry_high", "target", "stop"])
        w.writerows(new_log_rows)
    if session in ("open", "close"):
        state["last_run"][session] = f"{now:%Y-%m-%d}"
    save_json(STATE, state)
    print("\n".join(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
