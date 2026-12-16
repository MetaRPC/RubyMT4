# 📡 Streaming Ticks

> **Stream:** live ticks for one or more symbols. Yields `OnSymbolMqlTickInfo` (bid, ask, time) on a background thread; returns a `Subscription`.

**Check the first MT4 quote.** Match the exact broker symbol, including any suffix. For a bid of 1.08420, an ask of 1.08432 and a point size of 0.00001, the spread is 12 points. Convert both prices to integer points before subtracting (`108432 - 108420`).

The [offline Ruby example](https://github.com/MetaRPC/MetaRPC/blob/1ef1c6dbab8c80caa2a58cc87d8b22f184f969ae/quote-check/quote.rb) uses a clock at 10,000 ms. A quote stamped 9,800 ms is 200 ms old. Change the timestamp to 7,999 ms to see `stale`. The two-second cutoff is just for this exercise. Compare timestamps on the same clock and in the same units.

[Watch the MT4 WebSocket walkthrough](https://mrpc.pro/tutorials/console/mt4-websocket?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quote_stream&utm_content=rubymt4_en) to compare the subscription, incoming quotes and cleanup in the console. Use the SDK calls below in your application.

<details>
<summary>MT4 WebSocket walkthrough in 15 more languages</summary>
<p><a lang="es" hreflang="es" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=es&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_es">Español</a> · <a lang="pt" hreflang="pt" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=pt&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_pt">Português</a> · <a lang="fr" hreflang="fr" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=fr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_fr">Français</a> · <a lang="ru" hreflang="ru" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=ru&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_ru">Русский</a> · <a lang="zh" hreflang="zh" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=zh&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_zh">中文</a> · <a lang="ja" hreflang="ja" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=ja&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_ja">日本語</a> · <a lang="ko" hreflang="ko" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=ko&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_ko">한국어</a> · <a lang="vi" hreflang="vi" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=vi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_vi">Tiếng Việt</a> · <a lang="id" hreflang="id" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=id&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_id">Bahasa Indonesia</a> · <a lang="th" hreflang="th" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=th&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_th">ไทย</a> · <a lang="tr" hreflang="tr" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=tr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_tr">Türkçe</a> · <a lang="ar" hreflang="ar" dir="rtl" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=ar&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_ar">العربية</a> · <a lang="hi" hreflang="hi" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=hi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_hi">हिन्दी</a> · <a lang="bn" hreflang="bn" dir="ltr" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=bn&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_bn">বাংলা</a> · <a lang="ur" hreflang="ur" dir="rtl" href="https://mrpc.pro/tutorials/console/mt4-websocket?lang=ur&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quote_stream&amp;utm_content=rubymt4_ur">اردو</a></p>
</details>

**API Information:**

* **Low-level API:** `MT4Account#on_symbol_tick` (aliases `subscribe_ticks`, `subscribe_quotes`) (from the `metarpc_mt4` gem)
* **gRPC service:** `mt4_term_api.SubscriptionService`
* **Proto definition:** `OnSymbolTick` (server-streaming)

### RPC

* **Service:** `mt4_term_api.SubscriptionService`
* **Method:** `OnSymbolTick(OnSymbolTickRequest) → stream OnSymbolTickReply`
* **Low-level client (generated):** `Mt4TermApi::SubscriptionService::Stub#on_symbol_tick(request, metadata:)`

---

## 💬 Just the essentials

* **What it is.** A push stream of ticks — no polling.
* **Why you need it.** Live prices for a dashboard, a scalping loop, or a signal engine.
* **Yields `OnSymbolMqlTickInfo`.** The SDK unwraps each reply to `reply.data.symbol_tick` and calls your block.

---

## 🧱 Signature

```ruby
class MetaRPC::MT4::MT4Account
  # Subscribe to ticks for `symbols` (String or Array). Yields OnSymbolMqlTickInfo on a
  # background thread. Returns a Subscription; call .cancel to stop.
  def on_symbol_tick(symbols) { |tick| ... } -> MetaRPC::MT4::Subscription
end
```

**Request message:** `OnSymbolTickRequest { repeated string symbol_names = 1; }`

**Reply (stream):** `OnSymbolTickReply { OnSymbolTickData data; … }` — `OnSymbolTickData { OnSymbolMqlTickInfo symbol_tick; string terminal_instance_guid_id; }`. Your block receives the `symbol_tick`.

---

## 🔽 Input

| Argument | Type | Description |
|----------|------|-------------|
| `symbols` | `Array<String>` (or a single `String`) | Symbols to stream. A lone string is wrapped for you. |
| `&block` | block | Called with each `OnSymbolMqlTickInfo`. |

---

## ⬆️ Yielded — `OnSymbolMqlTickInfo`

| Field (proto) | Ruby accessor | Type | Description |
| ------------- | ------------- | ---- | ----------- |
| `symbol` | `symbol` | `String` | The symbol this tick is for. |
| `bid` | `bid` | `Float` | Best bid. |
| `ask` | `ask` | `Float` | Best ask. |
| `last` | `last` | `Float` | Last price (often `0` on FX). |
| `volume` | `volume` | `Integer` | Tick volume. |
| `time` | `time` | `Timestamp` | Tick time (broker time zone). |
| `time_utc` | `time_utc` | `Timestamp` | Tick time (UTC). |
| `time_msc` | `time_msc` | `Integer` | Tick time in ms (broker). |
| `time_msc_utc` | `time_msc_utc` | `Integer` | Tick time in ms (UTC). |

---

## 🧩 Notes & Tips

* **Returns a `Subscription`** — keep it and call `sub.cancel` to stop. See the [Subscription contract](./Streaming_Methods.Overview.md#the-subscription-contract).
* **Don't `cancel` inside the block** — deadlocks. Cancel from the main thread.
* **Blocking convenience** — [`MT4Service#each_tick(symbols, seconds:)`](../../MT4Service/MT4Service.Overview.md) subscribes, pumps for N seconds, and cancels for you.
* **No auto-reconnect** — on a drop, `sub.error` is set; resubscribe yourself.

---

## 🔗 Usage Examples

### 1) Run for 5 seconds

```ruby
got = 0
sub = acct.on_symbol_tick("EURUSD") do |tick|
  got += 1
  puts "#{tick.symbol} #{tick.bid}/#{tick.ask}"
end
sleep 5
sub.cancel
puts "received #{got} (#{sub.count} total)"
```

### 2) Several symbols

```ruby
sub = acct.on_symbol_tick(%w[EURUSD GBPUSD]) { |t| puts "#{t.symbol} #{t.bid}" }
sleep 3
sub.cancel
```

### 3) Cancel from the main thread on a condition

```ruby
done = false
sub = acct.on_symbol_tick("EURUSD") { |t| done = true if t.bid >= 1.1000 }
sleep 0.1 until done || !sub.alive?
sub.cancel
```

---

## 📚 See Also

* [Quote](../3.%20Symbols_Quotes/Quote.md) — one-shot price (poll).
* [OnTrade](./OnTrade.md) — order events.
* **Friendly layer:** [`MT4Service#subscribe_ticks` / `#each_tick`](../../MT4Service/MT4Service.Overview.md).

---

**Back to:** [Streaming Methods — Overview](./Streaming_Methods.Overview.md) · [MT4Account — Master Overview](../MT4Account.Master.Overview.md)
