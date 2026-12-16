# RubyMT4 SDK

> Idiomatic Ruby gem SDK for MetaTrader 4 algorithmic trading automation.

[![Docs](https://img.shields.io/badge/docs-RubyMT4-blue.svg)](https://metarpc.github.io/RubyMT4/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

📄 **Full Documentation**: [https://metarpc.github.io/RubyMT4/](https://metarpc.github.io/RubyMT4/)

**Connect to MT4.** [Find the Ruby MT4 install command and docs](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_en&platform=mt4#mt4). [Preview the Ruby REST request in LiveCodes](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4--ruby%22) without a key. To check a [connected MT4 demo terminal](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mt4_first_read&utm_content=rubymt4_en), run the copied example privately. Keep keys out of the browser editor. [Compare broker server latency](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_en) from Germany and Singapore.

In VS Code, use the [read-only Ruby snippet](https://github.com/MetaRPC/MetaRPC/tree/main/editor) `mrpc-mt4` to check a connected demo terminal. It prints only the HTTP status.

[Check five sample quotes in Ruby](https://godbolt.org/clientstate/eyJzZXNzaW9ucyI6W3siaWQiOjEsImxhbmd1YWdlIjoicnVieSIsInNvdXJjZSI6IiMgTWV0YVJQQyB8IFN5bnRoZXRpYyBxdW90ZXMgaW4gaW50ZWdlciBwb2ludHMsIHRpbWVzIGluIG1zLiBObyBhY2NvdW50IG5lZWRlZC5cbmRlZiBjaGVjayhiaWQsIGFzaywgYWdlX21zKVxuICByZXR1cm4gJ2Z1dHVyZScgaWYgYWdlX21zIDwgMFxuICByZXR1cm4gJ3N0YWxlJyBpZiBhZ2VfbXMgPiAyMDAwXG4gIHJldHVybiAnY3Jvc3NlZCcgaWYgYXNrIDwgYmlkXG5cbiAgXCJzcHJlYWQ9I3thc2sgLSBiaWR9XCJcbmVuZFxuXG5bXG4gIFsxMDg0MjAsIDEwODQzMiwgOTgwMF0sIFsxMDg0MjAsIDEwODQzMiwgNzk5OV0sXG4gIFsxMDg0MzIsIDEwODQyMCwgOTkwMF0sIFsxMDg0MjAsIDEwODQzMiwgMTAwMDFdLFxuICBbMTA4NDIwLCAxMDg0MjAsIDgwMDBdXG5dLmVhY2ggZG8gfGJpZCwgYXNrLCB0aW1lfFxuICBwdXRzIGNoZWNrKGJpZCwgYXNrLCAxMDAwMCAtIHRpbWUpXG5lbmRcbiIsImV4ZWN1dG9ycyI6W3siY29tcGlsZXIiOnsiaWQiOiJydWJ5MzM0IiwibGlicyI6W10sIm9wdGlvbnMiOiIifSwic3RkaW4iOiIiLCJhcmd1bWVudHMiOiIifV19XX0=) in Compiler Explorer. Try changing the age of an MT4 quote. Use synthetic data only. [Local code and 16 language guides](https://github.com/MetaRPC/MetaRPC/tree/main/quote-check).

<details>
<summary>MT4 SDK setup in 16 languages</summary>

[English](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_en&platform=mt4#mt4) · [Русский](https://mrpc.pro/sdks/ruby?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_ru&platform=mt4#mt4) · [中文](https://mrpc.pro/sdks/ruby?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_zh&platform=mt4#mt4) · [日本語](https://mrpc.pro/sdks/ruby?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_ja&platform=mt4#mt4) · [한국어](https://mrpc.pro/sdks/ruby?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_ko&platform=mt4#mt4) · [Español](https://mrpc.pro/sdks/ruby?lang=es&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_es&platform=mt4#mt4) · [हिन्दी](https://mrpc.pro/sdks/ruby?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_hi&platform=mt4#mt4) · [Français](https://mrpc.pro/sdks/ruby?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_fr&platform=mt4#mt4) · [العربية](https://mrpc.pro/sdks/ruby?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_ar&platform=mt4#mt4) · [Português](https://mrpc.pro/sdks/ruby?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_pt&platform=mt4#mt4) · [ไทย](https://mrpc.pro/sdks/ruby?lang=th&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_th&platform=mt4#mt4) · [বাংলা](https://mrpc.pro/sdks/ruby?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_bn&platform=mt4#mt4) · [اردو](https://mrpc.pro/sdks/ruby?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_ur&platform=mt4#mt4) · [Tiếng Việt](https://mrpc.pro/sdks/ruby?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_vi&platform=mt4#mt4) · [Türkçe](https://mrpc.pro/sdks/ruby?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_tr&platform=mt4#mt4) · [Bahasa Indonesia](https://mrpc.pro/sdks/ruby?lang=id&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=rubymt4_id&platform=mt4#mt4)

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
