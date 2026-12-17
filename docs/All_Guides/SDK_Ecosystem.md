---
title: "MT4 Trade Copier in Ruby | Check the follower lot step"
description: "Test a 1.5× lot multiplier in Ruby with two sample orders. Connect RubyMT4 to RubyCopier and check the follower’s demo account for a copied close."
---

# The MetaRPC SDK family

> Where RubyMT4 sits — and how it pairs with the **Trade Copier** to mirror a strategy across accounts.

RubyMT4 connects to one MT4 account. RubyCopier manages copying between accounts. Both use gRPC over TLS. Use the [MT4 explorer](https://mrpc.pro/explorer/mt4-client?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_en_explorer) to check the follower symbol. The copier needs the owner key in `ApiKey` metadata and the `user_key` request field. Keep it on your server.

| Family | Job | Endpoint | SDKs |
| ------ | --- | -------- | ---- |
| **Terminal SDKs** | operate **one** trading account — connect, read, trade, stream | `mt4.mrpc.pro:443` (MT4) | **RubyMT4**, GoMT4, CSharpMT4, CppMT4, JavaMT4, PyMT4, NodeMT4 (+ MT5 variants) |
| **Copier SDKs** | mirror trades **between** accounts (master → followers) | `copy.mrpc.pro:443` | [RubyCopier](https://github.com/MetaRPC/RubyCopier), NodeCopier, GoCopier, CSharpCopier, PyCopier, … |

**RubyMT4 is a Terminal SDK.** When you want to *replicate* what happens on one account to others, reach for the **Copier** SDK — in Ruby that's **[RubyCopier](https://github.com/MetaRPC/RubyCopier)** (`metarpc_copier`).

---

## How RubyMT4 and RubyCopier relate

|  | **RubyMT4** (this SDK) | **RubyCopier** |
| --- | --- | --- |
| Scope | one account | a master → follower **pair** |
| Does | `connect`, quotes, `buy_market`, streams | `start` · `list` · `pause` · `remove` a copier |
| Endpoint | `mt4.mrpc.pro:443` | `copy.mrpc.pro:443` |
| Thinks in | ticks, orders (= positions on MT4) | risk sizing, pause/resume, copy logs |

**One sentence:** RubyMT4 is where trades are *produced and observed* on an account; RubyCopier is how they're *distributed* to followers.

### The bridge — a shared terminal session

A copier account carries an optional **`id`** — a terminal session GUID. That's exactly the value RubyMT4 obtains on connect: after `connect` / `connect_ex`, the session GUID (`terminal_instance_guid`) lives on **`mt4.account.server_guid`**. So an account you're already running with RubyMT4 can be enrolled into a copier without the copier reconnecting it — pass that GUID (hyphenated via `RubyCopier.to_hyphen_guid`) as the account `id`.

RubyCopier understands account **`type`** values `MT4` (and `MT5`, cTrader `CT`, TradeLocker `TL`) — the same MRPC-hosted terminals RubyMT4 drives.

---

## Check MT4 copier volumes in Ruby

A source order is 0.03 lots. A 1.5× multiplier requests 0.045 lots on the follower. If the broker accepts multiples of 0.01, that value falls between steps. Rounding up to 0.05 changes the requested exposure.

[Run the example in TryRuby](https://try.ruby-lang.org/playground/#code=%23%20MT4%20%2F%20RubyCopier%0A%23%20Units%20of%200.001%20lot.%20Multiplier%203%2F2.%0Adef%20check%28master_milli%2C%20step_milli%29%0A%20%20valid%20%3D%20%5Bmaster_milli%2C%20step_milli%5D.all%3F%20do%20%7Cn%7C%0A%20%20%20%20n.is_a%3F%28Integer%29%20%26%26%20n.between%3F%281%2C%201_000_000%29%0A%20%20end%0A%20%20return%20%22INPUT%22%20unless%20valid%0A%20%20scaled%20%3D%20master_milli%20%2A%203%0A%20%20scaled%20%25%20%282%20%2A%20step_milli%29%20%3D%3D%200%20%3F%20%22STEP_OK%22%20%3A%20%22CHECK_STEP%22%0Aend%0A%0Aputs%20check%2830%2C%2010%29%0Aputs%20check%2840%2C%2010%29%0Aputs%20check%2830%2C%200%29) · [Compare broker settings](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_en_sizing)

Use the sample integers only. Keep keys, account numbers and passwords out of shared editors. Select **Run** and change the first argument from `30` to `40`.

```ruby
# MT4 / RubyCopier
# Units of 0.001 lot. Multiplier 3/2.
def check(master_milli, step_milli)
  valid = [master_milli, step_milli].all? do |n|
    n.is_a?(Integer) && n.between?(1, 1_000_000)
  end
  return "INPUT" unless valid
  scaled = master_milli * 3
  scaled % (2 * step_milli) == 0 ? "STEP_OK" : "CHECK_STEP"
end

puts check(30, 10)
puts check(40, 10)
puts check(30, 0)
```

| Source lots | Follower step | Result with 1.5× |
| --- | --- | --- |
| 0.03 | 0.01 | `CHECK_STEP` · 0.045 falls between steps |
| 0.04 | 0.01 | `STEP_OK` · 0.06 fits the step |
| 0.03 | 0 | `INPUT` · check the symbol specification |

The example uses thousandths of a lot and a multiplier of 3/2. It assumes a zero-based grid and positive integers up to one million. It checks divisibility before rounding. Check the actual follower symbol, contract size, minimum, maximum and available margin separately. The example makes no network requests and places no orders.

[Check a missing trade in the copier logs](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_en_video). Compare both the opening and closing records on the follower. A successful start only confirms configuration.

## End-to-end: run a strategy on the master, replicate to a follower

> **Demo accounts only.** The following integration starts a real copier and uses billable services. Use two empty, isolated demo accounts. The order line is commented out. Before stopping the copier, verify the close on each account. Removing a copier does not confirm that an open position was closed. Disconnect test terminals when finished.

```ruby
require "metarpc_mt4"
require "rubycopier"      # git clone'd alongside; see Install below

KEY = ENV["MRPC_API_KEY"]   # owner key — note: TRIAL is NOT accepted by the copier

# 1 · Operate the MASTER account with RubyMT4
master = MetaRPC::MT4::MT4Sugar.create("mt4.mrpc.pro", 443, api_key: KEY)
master.quick_connect(ENV["MASTER_LOGIN"].to_i, ENV["MASTER_PASSWORD"], "EGlobal-Demo")
master_session_id = RubyCopier.to_hyphen_guid(master.account.server_guid)  # the ConnectEx GUID → copier id

# 2 · Start a copier: MASTER → FOLLOWER (RubyCopier, on copy.mrpc.pro)
copier = RubyCopier::CopierService.new("copy.mrpc.pro:443", user_key: KEY)
rep = copier.start(
  risk_type:  "LotMultiplier",   # or "FixedLot" + risk_value "0.1"
  risk_value: "1.0",
  copy_sl: true, copy_tp: true,
  master: { type: "MT4", user: ENV["MASTER_LOGIN"].to_i, password: ENV["MASTER_PASSWORD"],
            server: "EGlobal-Demo", id: master_session_id },
  slave:  { type: "MT4", user: ENV["SLAVE_LOGIN"].to_i,  password: ENV["SLAVE_PASSWORD"],
            server: "EGlobal-Demo" },
)
abort "copier start failed: #{rep.error}" unless rep.ok
puts "copier ##{rep.copier_id} running"

# 3 · Trades you now place on the master via RubyMT4 replicate to the follower
# master.buy_market("EURUSD", 0.01)
# … the copier mirrors the open (and the later close) onto the follower account

# 4 · Tidy up
copier.remove(rep.copier_id)
```

> **Install:** RubyCopier isn't on RubyGems — clone it (`git clone https://github.com/MetaRPC/RubyCopier.git && cd RubyCopier && bundle install`) and `require` its `lib/rubycopier`, or point a Gemfile at the repo: `gem "metarpc_copier", git: "https://github.com/MetaRPC/RubyCopier.git"`.

**Risk sizing** (the copier's `risk_type`): `FixedLot` · `LotMultiplier` · `BalanceMultiplier` · `FixedBalanceMultiplier` · `EquityMultiplier`. Plus `copy_sl` / `copy_tp` / `copy_pending_orders` / `reverse_copy`. Manage a running copier with `copier.list`, `copier.pause(id, paused: true)` and `copier.remove(id)`.

---

## 🧩 Notes & gotchas

- **Two services, two endpoints.** RubyMT4 talks to `mt4.mrpc.pro`; RubyCopier to `copy.mrpc.pro`. The copier is a *companion* service, not a replacement.
- **Owner key required for the copier.** `TRIAL` works for a first look on a terminal, but `CopierService.new` **raises** without a real owner `user_key`.
- **Transport success ≠ broker execution.** A successful `start` means the copier was created — confirm the follower actually opened the trade (RubyCopier's logs, or read the follower with RubyMT4's `open_orders`).
- **Demo-first.** Use disposable demo accounts for copier tests. Hosted terminals and running copiers are billed separately (see [pricing](https://mrpc.pro/?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_step_check&utm_content=rubymt4_en_price#pricing)).

---

## See also

- **Copier SDK:** [RubyCopier on GitHub](https://github.com/MetaRPC/RubyCopier) · [RubyCopier docs](https://metarpc.github.io/RubyCopier/) · [Quickstart](https://metarpc.github.io/RubyCopier/quickstart/).
- **This SDK:** [Getting Started](./GETTING_STARTED.md) · [Project Map](./PROJECT_MAP.md) · [MT4Sugar](../MT4Sugar/MT4Sugar.API_Overview.md).
