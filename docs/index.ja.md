---
title: "MetaTrader 4 API — Ruby SDK"
description: "MetaRPCを使ってRubyアプリからMetaTrader 4に接続。口座情報や相場データの取得、gRPC連携、取引コピーの導入方法を紹介します。"
hide:
  - navigation
  - toc
---

# MetaTrader 4 API — Ruby SDK

> **セッションID:** `connect` / `connect_ex`で接続すると、サーバーは`terminal_instance_guid`に端末セッションのGUIDを返します。以降のリクエストにはSDKがこのセッションを使用するため、接続前に端末IDを取得する必要はありません。

!!! info "MetaRPCでMT4をアプリに接続"

    MetaRPCは、開発者向けのAPIとホスティング型端末のインフラを提供します。SDKの動作要件に応じて、Windows、macOS、Linux上でクライアントを開発できます。ブローカー口座と取引判断は利用者が管理します。MetaRPCが投資を行ったり、顧客の取引資金を保管・運用したりすることはありません。

    ホスティングサービスは有料です。まずデモ口座で、連携に必要な機能を確認してから実口座での利用を検討してください。

    [APIの設定方法と料金](https://mrpc.pro/start/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_setup)

    [ブラウザーでAPIを試す](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_playground#live-code)

    [取引コピーを確認する](https://mrpc.pro/start/copier?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_copier)

    **プレビュー版SDK:** 対応メソッドと制限を確認してください。ガイドが公開されていても、すべての機能が本番利用に対応しているとは限りません。

> このページは日本語です。リンク先のSDKガイドとリファレンスは現在英語です。未翻訳のページには、その旨と英語の原文へのリンクを表示します。

[MT4 の REST リクエストを Ruby で確認する](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ja-ruby%22)。LiveCodes にキーを入力しないでください。[MT4 のデモ端末を接続](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mt4_first_read&utm_content=rubymt4_ja)し、非公開の環境でコードを実行すると HTTP ステータスが表示されます。

<div class="hx-wrap" markdown="0">
<div class="hx-hero">
<p class="hx-sub">gRPCでMetaTrader 4に接続するRubyクライアント。口座情報や相場データの取得から、アプリで制御する取引リクエストまで。</p>
<div class="hx-stats">
<div class="hx-stat"><span class="hx-statV">3</span><span class="hx-statL">APIのレイヤー</span></div>
<div class="hx-stat"><span class="hx-statV">gRPC</span><span class="hx-statL">protobuf + TLS</span></div>
<div class="hx-stat"><span class="hx-statV">MT4</span><span class="hx-statL">ホスティング型端末</span></div>
<div class="hx-stat"><span class="hx-statV">Ruby</span><span class="hx-statL">gem</span></div>
</div>
</div>
<div class="hx-cards hx-cards-4">
<a href="All_Guides/Your_First_Project/" class="hx-gc hx-orange">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">はじめに</div>
<div class="hx-gcTitle">最初のプロジェクト</div>
<p class="hx-gcDesc">クライアントを設定し、デモ口座に接続して口座情報を取得します。注文を実行する前に、サンプル全体を確認してください。</p>
<div class="hx-gcCount">設定 · デモ口座</div>
</div>
</a>
<a href="All_Guides/GETTING_STARTED/" class="hx-gc hx-blue">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">学習</div>
<div class="hx-gcTitle">導入ガイド</div>
<p class="hx-gcDesc">インストール、APIキー、接続方法、SDKの構成など、アプリ開発を始めるための要件を確認します。</p>
<div class="hx-gcCount">インストール · 認証</div>
</div>
</a>
<a href="All_Guides/PROJECT_MAP/" class="hx-gc hx-purple">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">設計</div>
<div class="hx-gcTitle">プロジェクト構成</div>
<p class="hx-gcDesc">ファイルの配置と、低・中・高レベルの各レイヤーの関係を把握できます。</p>
<div class="hx-gcCount">構成 · レイヤー</div>
</div>
</a>
<a href="All_Guides/SDK_Ecosystem/" class="hx-gc hx-pink">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">連携</div>
<div class="hx-gcTitle">取引コピー</div>
<p class="hx-gcDesc">RubyMT4とRubyCopierを組み合わせ、コピー元からフォロワー口座へ取引をコピーする構成を紹介します。ロット数と銘柄の対応をデモ口座で確認してください。</p>
<div class="hx-gcCount">コピー元 → フォロワー</div>
</div>
</a>
</div>
<div class="hx-cards">
<a href="MT4Account/MT4Account.Master.Overview/" class="hx-gc hx-teal">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">リファレンス · 低レベル</div>
<div class="hx-gcTitle">MT4Account</div>
<p class="hx-gcDesc">gRPCとprotobufに直接アクセスし、リクエストを制御してレスポンスを確認します。</p>
<div class="hx-gcCount">gRPC · protobuf</div>
</div>
</a>
<a href="MT4Service/MT4Service.Overview/" class="hx-gc hx-rose">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">リファレンス · 中レベル</div>
<div class="hx-gcTitle">MT4Service</div>
<p class="hx-gcDesc">MT4Accountを包むインターフェース。扱いやすい引数とレスポンスオブジェクトをアプリで利用できます。</p>
<div class="hx-gcCount">引数 · レスポンス</div>
</div>
</a>
<a href="MT4Sugar/MT4Sugar.API_Overview/" class="hx-gc hx-green">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">リファレンス · 高レベル</div>
<div class="hx-gcTitle">MT4Sugar</div>
<p class="hx-gcDesc">よく使う操作や取引数量の計算を補助する関数です。結果とブローカーの制約を確認してください。</p>
<div class="hx-gcCount">補助関数 · 数量</div>
</div>
</a>
</div>
</div>
