# RubyMT4 SDK

> Idiomatic Ruby gem SDK for MetaTrader 4 algorithmic trading automation.

[![Docs](https://img.shields.io/badge/docs-RubyMT4-blue.svg)](https://metarpc.github.io/RubyMT4/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

📄 **Full Documentation**: [https://metarpc.github.io/RubyMT4/](https://metarpc.github.io/RubyMT4/)

**Connect to MT4.** [Find the Ruby MT4 install command and docs](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_en&platform=mt4#mt4). [Preview the Ruby REST request in LiveCodes](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4--ruby%22) without a key. To check a [connected MT4 demo terminal](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mt4_first_read&utm_content=rubymt4_en), run the copied example privately. Keep keys out of the browser editor. [Compare broker server latency](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_en) from Germany and Singapore.

In VS Code, use the [read-only Ruby snippet](https://github.com/MetaRPC/MetaRPC/tree/main/editor) `mrpc-mt4` to check a connected demo terminal. It prints only the HTTP status.

[Check five sample quotes in Ruby](https://godbolt.org/clientstate/eyJzZXNzaW9ucyI6W3siaWQiOjEsImxhbmd1YWdlIjoicnVieSIsInNvdXJjZSI6IiMgTWV0YVJQQyB8IFN5bnRoZXRpYyBxdW90ZXMgaW4gaW50ZWdlciBwb2ludHMsIHRpbWVzIGluIG1zLiBObyBhY2NvdW50IG5lZWRlZC5cbmRlZiBjaGVjayhiaWQsIGFzaywgYWdlX21zKVxuICByZXR1cm4gJ2Z1dHVyZScgaWYgYWdlX21zIDwgMFxuICByZXR1cm4gJ3N0YWxlJyBpZiBhZ2VfbXMgPiAyMDAwXG4gIHJldHVybiAnY3Jvc3NlZCcgaWYgYXNrIDwgYmlkXG5cbiAgXCJzcHJlYWQ9I3thc2sgLSBiaWR9XCJcbmVuZFxuXG5bXG4gIFsxMDg0MjAsIDEwODQzMiwgOTgwMF0sIFsxMDg0MjAsIDEwODQzMiwgNzk5OV0sXG4gIFsxMDg0MzIsIDEwODQyMCwgOTkwMF0sIFsxMDg0MjAsIDEwODQzMiwgMTAwMDFdLFxuICBbMTA4NDIwLCAxMDg0MjAsIDgwMDBdXG5dLmVhY2ggZG8gfGJpZCwgYXNrLCB0aW1lfFxuICBwdXRzIGNoZWNrKGJpZCwgYXNrLCAxMDAwMCAtIHRpbWUpXG5lbmRcbiIsImV4ZWN1dG9ycyI6W3siY29tcGlsZXIiOnsiaWQiOiJydWJ5MzM0IiwibGlicyI6W10sIm9wdGlvbnMiOiIifSwic3RkaW4iOiIiLCJhcmd1bWVudHMiOiIifV19XX0=) in Compiler Explorer. Try changing the age of an MT4 quote. Use synthetic data only. [Local code and 16 language guides](https://github.com/MetaRPC/MetaRPC/tree/main/quote-check). [Check a live MT4 tick with OnSymbolTick](docs/MT4Account/5.%20Streaming_Methods/OnSymbolTick.md).

<details>
<summary>MT4 SDK setup and demo videos in 16 languages</summary>
<p>Choose your language to install the SDK. The video shows how to connect to MT4, read an account, open and close a trade, then disconnect. Follow along only on a demo account.</p>
<ul>
<li lang="en" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=en&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_en&amp;platform=mt4#mt4">English</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_en">Your first MT4 console workflow (4:51)</a></li>
<li lang="es" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=es&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_es&amp;platform=mt4#mt4">Español</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_es">Tu primer flujo de trabajo con MT4 (5:55)</a></li>
<li lang="pt" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=pt&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_pt&amp;platform=mt4#mt4">Português</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=pt&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_pt">Seu primeiro fluxo de trabalho no MT4 (5:41)</a></li>
<li lang="fr" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=fr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_fr&amp;platform=mt4#mt4">Français</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=fr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_fr">Votre premier parcours dans la console MT4 (5:50)</a></li>
<li lang="ru" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=ru&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_ru&amp;platform=mt4#mt4">Русский</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=ru&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_ru">Первый сценарий работы с MT4 (5:41)</a></li>
<li lang="zh" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=zh&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_zh&amp;platform=mt4#mt4">中文</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=zh&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_zh">首次使用 MT4 控制台 (5:45)</a></li>
<li lang="ja" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=ja&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_ja&amp;platform=mt4#mt4">日本語</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_ja">MT4 コンソールを使ってみましょう (5:57)</a></li>
<li lang="ko" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=ko&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_ko&amp;platform=mt4#mt4">한국어</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=ko&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_ko">MT4 콘솔의 첫 번째 작업 흐름 (5:42)</a></li>
<li lang="vi" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=vi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_vi&amp;platform=mt4#mt4">Tiếng Việt</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=vi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_vi">Quy trình đầu tiên trên bảng điều khiển MT4 (4:51)</a></li>
<li lang="id" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=id&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_id&amp;platform=mt4#mt4">Bahasa Indonesia</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=id&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_id">Alur kerja pertama Anda di konsol MT4 (5:24)</a></li>
<li lang="th" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=th&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_th&amp;platform=mt4#mt4">ไทย</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=th&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_th">เริ่มใช้งานคอนโซล MT4 ครั้งแรก (5:03)</a></li>
<li lang="tr" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=tr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_tr&amp;platform=mt4#mt4">Türkçe</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=tr&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_tr">MT4 konsolunda ilk iş akışınız (5:27)</a></li>
<li lang="ar" dir="rtl"><a href="https://mrpc.pro/sdks/ruby?lang=ar&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_ar&amp;platform=mt4#mt4">العربية</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=ar&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_ar">خطواتك الأولى في وحدة تحكم MT4 (5:42)</a></li>
<li lang="hi" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=hi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_hi&amp;platform=mt4#mt4">हिन्दी</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=hi&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_hi">MT4 कंसोल में आपका पहला वर्कफ़्लो। (5:32)</a></li>
<li lang="bn" dir="ltr"><a href="https://mrpc.pro/sdks/ruby?lang=bn&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_bn&amp;platform=mt4#mt4">বাংলা</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=bn&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_bn">MT4 কনসোলে আপনার প্রথম কাজের ধাপ। (5:32)</a></li>
<li lang="ur" dir="rtl"><a href="https://mrpc.pro/sdks/ruby?lang=ur&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=sdk_quickstarts&amp;utm_content=rubymt4_ur&amp;platform=mt4#mt4">اردو</a> · <a href="https://mrpc.pro/tutorials/console/mt4-workflow?lang=ur&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=mt4_readme_walkthrough&amp;utm_content=rubymt4_ur">MT4 کنسول میں آپ کا پہلا ورک فلو۔ (5:19)</a></li>
</ul>
</details>

---

## 📦 Installation

Not published on rubygems; get it from the repository:

```bash
git clone https://github.com/MetaRPC/RubyMT4.git
```

Reference the gem by path from your `Gemfile` (the repository ships the generated gRPC stubs
in `package/`):

```ruby
source "https://rubygems.org"
gem "metarpc_mt4", path: "../path/to/RubyMT4"
```

Runtime dependencies (declared in the gemspec): `grpc >= 1.60`, `google-protobuf >= 4.26`,
`googleapis-common-protos-types >= 1.4`; Ruby >= 3.1. On Windows the gems are prebuilt
(`gem install grpc google-protobuf googleapis-common-protos-types`); on Debian 12 / Ruby 3.1
`gem install grpc` compiles from source (~45 min on 2 vCPU).

```ruby
require "metarpc_mt4"
client = MetaRPC::MT4::Client.new("mt4.mrpc.pro", 443, api_key: ENV["MRPC_API_KEY"], id: stable_uuid)
client.connect(login, password, server: "VantageFX-Demo", name: "my-bot")
client.account_summary.account_balance
client.quote("EURUSD").bid
client.order_send(symbol: "EURUSD", type: :buy, volume: 0.01, magic: 1, comment: "hi", slippage: 20).ticket
```

See `FLEET_AUDIT.md` for every verified call signature, and `examples/quickstart.rb`.

---

## 🏃 How to Run Examples

**Why does copying 0.03 lots at 1.5× fail on a 0.01 step?** Run a Ruby check without credentials or orders. [English](docs/All_Guides/SDK_Ecosystem.md) · [Español](docs/All_Guides/SDK_Ecosystem.es.md) · [日本語](docs/All_Guides/SDK_Ecosystem.ja.md) · [Português do Brasil](docs/All_Guides/SDK_Ecosystem.pt-BR.md)

Clone the repository and run the quickstart example out-of-the-box:

```bash
git clone https://github.com/MetaRPC/RubyMT4.git
cd RubyMT4
bundle install

export MRPC_API_KEY="your_api_key_here"        # Windows PowerShell: $env:MRPC_API_KEY="your_api_key_here"
export MT4_LOGIN=893310151 MT4_PASSWORD=... MT4_SERVER=VantageFX-Demo
bundle exec ruby examples/quickstart.rb        # TRADE=1 adds a 0.01-lot demo round-trip
ruby -Ilib test/test_client.rb                 # offline unit tests
```

---

## 🔑 API Key & Authentication

Connecting to MetaRPC production endpoints (`mt4.mrpc.pro:443`) requires an API key:

1. **Sign Up**: Create an account for free at [https://mrpc.pro/signup](https://mrpc.pro/signup?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_readme_signup&utm_content=rubymt4_en).
2. **Generate API Key**: In your MetaRPC Portal dashboard at [https://mrpc.pro/my](https://mrpc.pro/my), go to **API Keys** to generate and copy your personal API token.
3. **Configure Connection**: Pass your API key / token along with the server address (`mt4.mrpc.pro:443`) in your connection settings.

---

## 🆔 Automatic Account ID & Authentication

MetaRPC endpoints route calls using a terminal session identifier (`id`):
- When connecting via `Connect` / `ConnectEx`, the server automatically generates and returns a session GUID (`terminalInstanceGuid`).
- The SDK automatically captures this session ID and attaches both the `id` and `APIKey` headers on all subsequent calls (`AccountSummary`, `OrderSend`, streaming, etc.) — no manual `GetId` or `curl` calls required.
- Pass your API key directly to the Account/Client constructor or via the `MRPC_API_KEY` environment variable.

## 🌐 Production Endpoints

| Environment | Host | Port | Protocol |
| :--- | :--- | :--- | :--- |
| **Production** | `mt4.mrpc.pro` | `443` | TLS / gRPC |
| **Direct API UI (Swagger)** | `https://mt4.mrpc.pro/apiui` | `443` | HTTPS |
| **Portal Dashboard** | `https://mrpc.pro/my` | `443` | HTTPS |
| **Registration / API Key** | `https://mrpc.pro/signup` | `443` | HTTPS |

---

## 📄 Documentation & Guides

Explore comprehensive documentation at [https://metarpc.github.io/RubyMT4/](https://metarpc.github.io/RubyMT4/):
- 🚀 **Quick Start & First Project**
- 🔑 **Authentication & API Keys**
- 📡 **Live Market Data & gRPC Streaming**
- 💼 **Account Management & Order Execution**
- 📊 **Return Codes & Error Handling Reference**
