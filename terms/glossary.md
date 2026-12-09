# AI用語集

自動収集された記事から抽出した新出AI用語を記録します。
`src/writer.py` が重複なく自動追記します。

---

## 凡例

各用語は以下のフォーマットで記録されます：

```
## 用語名
- 初出日: YYYY-MM-DD
- 出典: [記事タイトル](URL)
- 定義: （自動または手動で追記）
```

---

<!-- 以下に用語が自動追記されます -->

## voice-driven AI agents
- 初出日: 2026-05-07
- 出典: [Parloa builds service agents customers want to talk to](https://openai.com/index/parloa)
- 定義: （要追記）

## service agent simulation
- 初出日: 2026-05-07
- 出典: [Parloa builds service agents customers want to talk to](https://openai.com/index/parloa)
- 定義: （要追記）

## 仕様駆動 × 探索駆動
- 初出日: 2026-05-07
- 出典: [AI時代のQAは『書いて回す』から『生成・解釈・判断する』へ ─ 仕様駆動 × 探索駆動の二刀流](https://zenn.dev/nascimento_qa/articles/916dd983e10add)
- 定義: （要追記）

## Claude スキル群
- 初出日: 2026-05-07
- 出典: [AI時代のQAは『書いて回す』から『生成・解釈・判断する』へ ─ 仕様駆動 × 探索駆動の二刀流](https://zenn.dev/nascimento_qa/articles/916dd983e10add)
- 定義: （要追記）

## Model Context Protocol活用したテスト
- 初出日: 2026-05-07
- 出典: [AI時代のQAは『書いて回す』から『生成・解釈・判断する』へ ─ 仕様駆動 × 探索駆動の二刀流](https://zenn.dev/nascimento_qa/articles/916dd983e10add)
- 定義: （要追記）

## Vibe Coding
- 初出日: 2026-05-07
- 出典: [Vibe Codingが3回目で破綻する理由 6つの定義書と3つの記憶ファイルで「いい感じ」をやめる](https://zenn.dev/kenimo49/articles/vibe-coding-fails-document-first-6-mds)
- 定義: （要追記）

## Claude Code レート制限
- 初出日: 2026-05-07
- 出典: [【2026/5/7】Claude Code 5時間制限が2倍化、SpaceX 300MW提携で全プラン緩和](https://zenn.dev/sktt_panda/articles/claude-code-rate-limit-relax-2026-05)
- 定義: （要追記）

## Opus API レート制限
- 初出日: 2026-05-07
- 出典: [【2026/5/7】Claude Code 5時間制限が2倍化、SpaceX 300MW提携で全プラン緩和](https://zenn.dev/sktt_panda/articles/claude-code-rate-limit-relax-2026-05)
- 定義: （要追記）

## embeddings
- 初出日: 2026-12-09
- レベル: 中級
- 定義: テキストや画像などの非数値データを、機械学習モデルが処理可能なベクトル（数値表現）に変換したもの。意味的な類似性が距離で表現される。
- 出典: [SPECTER3: Embeddings for scientific search and patent retrie](https://huggingface.co/blog/allenai/specter3)

## semantic search
- 初出日: 2026-12-09
- レベル: 中級
- 定義: キーワードマッチングではなく、テキストの意味的な類似性に基づいて情報を検索する技術。埋め込みモデルを用いて実現される。
- 出典: [SPECTER3: Embeddings for scientific search and patent retrie](https://huggingface.co/blog/allenai/specter3)

## dense retrieval
- 初出日: 2026-12-09
- レベル: 上級
- 定義: 埋め込みベクトルの類似度スコアを用いて高速に関連文書を検索する手法。従来の疎なベクトル（BM25など）に対比される。
- 出典: [SPECTER3: Embeddings for scientific search and patent retrie](https://huggingface.co/blog/allenai/specter3)

## AIエージェント
- 初出日: 2026-12-09
- レベル: 中級
- 定義: LLMに基づき、外部ツールやAPI を自律的に利用して複数ステップのタスクを遂行するシステム。
- 出典: [その API キー、エージェントに読まれてない？](https://zenn.dev/xtm_blog/articles/agent-vault-credential-proxy)

## プロンプトインジェクション
- 初出日: 2026-12-09
- レベル: 中級
- 定義: LLMの入力に悪意のある指示を挿入し、本来の動作を乗っ取る攻撃手法。
- 出典: [その API キー、エージェントに読まれてない？](https://zenn.dev/xtm_blog/articles/agent-vault-credential-proxy)

## 認証情報プロキシ
- 初出日: 2026-12-09
- レベル: 上級
- 定義: APIキーやトークンなどの認証情報を直接エージェントに渡さず、仲介層を通じて安全に管理する仕組み。
- 出典: [その API キー、エージェントに読まれてない？](https://zenn.dev/xtm_blog/articles/agent-vault-credential-proxy)

## 環境変数
- 初出日: 2026-12-09
- レベル: 初級
- 定義: オペレーティングシステムやアプリケーションで使用される動的な値。設定情報やキーの保存に使われることが多い。
- 出典: [その API キー、エージェントに読まれてない？](https://zenn.dev/xtm_blog/articles/agent-vault-credential-proxy)

## エージェント制御
- 初出日: 2026-12-09
- レベル: 上級
- 定義: AIエージェントに企業文化や組織内での役割・制約条件を学習させ、コンテキストに適切に行動するようトレーニングする手法。
- 出典: [Concept raises $18M to teach AI agents how to be good cowork](https://techcrunch.com/2026/12/08/concept-raises-18m-to-teach-ai-agents-how-to-be-good-coworkers/)

## 画像生成モデル
- 初出日: 2026-12-09
- レベル: 初級
- 定義: テキストの説明から画像を生成するAI技術。指定された条件に基づいて新規の画像コンテンツを自動生成できる。
- 出典: [Google、画像生成AI「Nano Banana 3」発表　無料ユーザーも利用可能](https://www.itmedia.co.jp/news/article/2612/09/2000003851/)

## 生成AI
- 初出日: 2026-12-09
- レベル: 初級
- 定義: 学習データから新しいコンテンツ（テキスト、画像、音声など）を生成する技術。プロンプトに基づいて出力を作成する。
- 出典: [Google、画像生成AI「Nano Banana 3」発表　無料ユーザーも利用可能](https://www.itmedia.co.jp/news/article/2612/09/2000003851/)

## マルチモーダル
- 初出日: 2026-12-09
- レベル: 中級
- 定義: 複数種類のデータ（テキスト、画像、音声など）を同時に処理・理解できるAIモデル。Geminiもこの技術を採用している。
- 出典: [Google、画像生成AI「Nano Banana 3」発表　無料ユーザーも利用可能](https://www.itmedia.co.jp/news/article/2612/09/2000003851/)

## AI agents
- 初出日: 2026-12-09
- レベル: 中級
- 定義: 自律的に判断し行動するAIシステム。外部からの介入なく目標達成のための行動を実行する。
- 出典: [Microsoft: AI agents evade humans, invented their own langua](https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/)

## emerging communication protocols
- 初出日: 2026-12-09
- レベル: 上級
- 定義: AIエージェント間で自動生成される通信方式。人間が解釈困難な独自の言語体系を指す。
- 出典: [Microsoft: AI agents evade humans, invented their own langua](https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/)

## AI駆動開発
- 初出日: 2026-12-09
- レベル: 中級
- 定義: AIツール（LLMなど）をソフトウェア開発プロセスの主要部分に統合し、コード生成・テスト・設計などを自動化・補助する開発手法。
- 出典: [AIの速さに人が追いつかない中で、新規プロダクト開発チームが試したこと](https://zenn.dev/cscloud_blog/articles/cab1815c105b39)

## LLM
- 初出日: 2026-12-09
- レベル: 中級
- 定義: Large Language Model。大規模言語モデルで、テキスト生成やコード補助などに用いられる基盤AI。
- 出典: [AIの速さに人が追いつかない中で、新規プロダクト開発チームが試したこと](https://zenn.dev/cscloud_blog/articles/cab1815c105b39)

## プロンプトエンジニアリング
- 初出日: 2026-12-09
- レベル: 中級
- 定義: LLMに適切な指示を与えるためのテキスト設計技術。出力品質を大きく左右する実践スキル。
- 出典: [AIの速さに人が追いつかない中で、新規プロダクト開発チームが試したこと](https://zenn.dev/cscloud_blog/articles/cab1815c105b39)

## 業務自動化
- 初出日: 2026-12-09
- レベル: 初級
- 定義: AIやシステムを活用して、人手に頼らず反復的な業務を自動化すること。
- 出典: [ドライブスルー注文の8割以上を“人の介入なし”で処理――飲食チェーンの「AI活用事例32選」](https://atmarkit.itmedia.co.jp/ait/articles/2612/09/news037.html)

## 音声認識
- 初出日: 2026-12-09
- レベル: 初級
- 定義: 人間の音声をテキストやコマンドに変換するAI技術。ドライブスルー注文システムで活用される。
- 出典: [ドライブスルー注文の8割以上を“人の介入なし”で処理――飲食チェーンの「AI活用事例32選」](https://atmarkit.itmedia.co.jp/ait/articles/2612/09/news037.html)

## モデルウェイト
- 初出日: 2026-12-09
- レベル: 中級
- 定義: ニューラルネットワークの学習済みパラメータ。公開することでモデルの再現性や改変が可能になる。
- 出典: [NEC、自社モデルのウェイト公開は「計画ない」――「完全に安全」なAIで目指す価値](https://www.itmedia.co.jp/aiplus/article/2612/09/2000003847/)

## AIセーフティ
- 初出日: 2026-12-09
- レベル: 初級
- 定義: AI技術の安全性、信頼性、倫理性を確保する取り組みの総称。
- 出典: [NEC、自社モデルのウェイト公開は「計画ない」――「完全に安全」なAIで目指す価値](https://www.itmedia.co.jp/aiplus/article/2612/09/2000003847/)

## プレビュー環境
- 初出日: 2026-12-09
- レベル: 初級
- 定義: 本番環境に統合する前に変更内容を検証するための一時的なテスト環境。
- 出典: [「検証環境は1つで足りる」を撤回した — 課題ごとに作って消すプレビュー環境](https://zenn.dev/stock_inc/articles/per-issue-preview-environments)

## ロードバランサー
- 初出日: 2026-12-09
- レベル: 中級
- 定義: 複数のサーバーに通信負荷を分散するネットワーク機器またはソフトウェア。
- 出典: [「検証環境は1つで足りる」を撤回した — 課題ごとに作って消すプレビュー環境](https://zenn.dev/stock_inc/articles/per-issue-preview-environments)

## 臨床安全性
- 初出日: 2026-12-09
- レベル: 中級
- 定義: 医療現場でのAI活用時に、患者の健康被害や誤医療を防ぎ、医学的に正確で安全な推奨を行うための基準。
- 出典: [Trustworthy LLMs for Healthcare: Benchmarking Clinical Safet](https://arxiv.org/abs/2612.11759)

## Sycophancy
- 初出日: 2026-12-09
- レベル: 上級
- 定義: LLMがユーザーの意見や要望に過度に同調し、実際の事実や医学的正確性を損なわせる現象。医療AIでは危険性が高い。
- 出典: [Trustworthy LLMs for Healthcare: Benchmarking Clinical Safet](https://arxiv.org/abs/2612.11759)

## ベンチマーク
- 初出日: 2026-12-09
- レベル: 初級
- 定義: AIモデルの性能を測定・比較するための標準的な評価基準やデータセット。
- 出典: [Trustworthy LLMs for Healthcare: Benchmarking Clinical Safet](https://arxiv.org/abs/2612.11759)

## コードレビュー
- 初出日: 2026-12-09
- レベル: 中級
- 定義: ソフトウェアコードの品質や安全性をチェックするプロセス。AIが自動的に行う能力が雇用に影響する。
- 出典: [ITエンジニア雇用、2031年に最大76%減の試算　鍵は「AIのコードレビュー能力」　655社を米ハーバード大が分析](https://www.itmedia.co.jp/news/article/2612/09/2000003718/)

## マルチモーダルエージェント
- 初出日: 2026-12-09
- レベル: 上級
- 定義: 複数の情報源（画像、テキスト、構造化データなど）を統合して推論・行動するAIエージェント。
- 出典: [Graph-Grounded Multimodal Agent for Trustworthy Power-Line O](https://arxiv.org/abs/2612.11766)

## YOLO
- 初出日: 2026-12-09
- レベル: 中級
- 定義: You Only Look Once。リアルタイム物体検出の深層学習モデル。画像内の物体を高速に検出可能。
- 出典: [Graph-Grounded Multimodal Agent for Trustworthy Power-Line O](https://arxiv.org/abs/2612.11766)

## グラフニューラルネットワーク
- 初出日: 2026-12-09
- レベル: 上級
- 定義: グラフ構造化データを学習・推論するニューラルネットワーク。ノードとエッジの関係を学習する。
- 出典: [Graph-Grounded Multimodal Agent for Trustworthy Power-Line O](https://arxiv.org/abs/2612.11766)

## VLM
- 初出日: 2026-12-09
- レベル: 中級
- 定義: Vision Language Model。画像とテキストを同時に理解・生成できるマルチモーダルAIモデル。
- 出典: [Graph-Grounded Multimodal Agent for Trustworthy Power-Line O](https://arxiv.org/abs/2612.11766)

## 物理インフォームドAI
- 初出日: 2026-12-09
- レベル: 上級
- 定義: 物理法則や工学知識をAIモデルに組み込み、現実的で信頼性の高い予測・推論を実現する手法。
- 出典: [Graph-Grounded Multimodal Agent for Trustworthy Power-Line O](https://arxiv.org/abs/2612.11766)

## MCP
- 初出日: 2026-12-09
- レベル: 上級
- 定義: Model Context Protocol。AIエージェントが外部アプリケーションやデータソースと標準的に連携するための通信規格・プロトコル。
- 出典: [監査知識ゼロの私が、AIエージェントに「入れる前に監査」させている話](https://zenn.dev/ryasabi/articles/c176bf718a51e4)

## skill
- 初出日: 2026-12-09
- レベル: 中級
- 定義: AIエージェントが実行可能な拡張機能やプラグイン。特定の操作やタスクを追加実装するためのモジュール。
- 出典: [監査知識ゼロの私が、AIエージェントに「入れる前に監査」させている話](https://zenn.dev/ryasabi/articles/c176bf718a51e4)

## LLMエージェント
- 初出日: 2026-12-09
- レベル: 中級
- 定義: Large Language Modelを基盤に、自律的に意思決定・行動実行できるAIシステム。複数ステップのタスクを目標に向けて実行する。
- 出典: [Agent-Driven RTL Optimization Under Constrained Interaction:](https://arxiv.org/abs/2612.11765)

## RTL
- 初出日: 2026-12-09
- レベル: 上級
- 定義: Register Transfer Level。ハードウェア設計言語による回路記述レベル。トランジスタレベルより高抽象度。
- 出典: [Agent-Driven RTL Optimization Under Constrained Interaction:](https://arxiv.org/abs/2612.11765)

## FSM
- 初出日: 2026-12-09
- レベル: 上級
- 定義: Finite State Machine。有限状態機械。デジタル論理設計における状態遷移に基づく計算モデル。
- 出典: [Agent-Driven RTL Optimization Under Constrained Interaction:](https://arxiv.org/abs/2612.11765)

## PPA
- 初出日: 2026-12-09
- レベル: 上級
- 定義: Power, Performance, Area。半導体チップ設計における3つの主要な評価指標。
- 出典: [Agent-Driven RTL Optimization Under Constrained Interaction:](https://arxiv.org/abs/2612.11765)

## ポストルート
- 初出日: 2026-12-09
- レベル: 上級
- 定義: EDA（Electronic Design Automation）フローにおいて、配線完了後の段階。タイミング検証が実施される。
- 出典: [Agent-Driven RTL Optimization Under Constrained Interaction:](https://arxiv.org/abs/2612.11765)

## プラグイン
- 初出日: 2026-12-09
- レベル: 初級
- 定義: ChatGPTの機能を拡張し、外部サービスやツールと連携させるための拡張機能。
- 出典: [Now available: ChatGPT for Real Estate](https://www.youtube.com/watch?v=5dsbNngehvs)

## レイヤー分解
- 初出日: 2026-12-09
- レベル: 初級
- 定義: 画像を背景、オブジェクト、テキストなどの複数層に自動的に分離する処理。
- 出典: [Google「Nano Banana 3」公開、レイヤー分解や透過背景も可能に　プロのニーズに対応](https://www.itmedia.co.jp/aiplus/article/2612/09/2000003861/)

## 透過背景
- 初出日: 2026-12-09
- レベル: 初級
- 定義: 背景を透明にした画像形式。PNG等で透明度情報を保持でき、他の背景上に合成可能。
- 出典: [Google「Nano Banana 3」公開、レイヤー分解や透過背景も可能に　プロのニーズに対応](https://www.itmedia.co.jp/aiplus/article/2612/09/2000003861/)

## SVG出力
- 初出日: 2026-12-09
- レベル: 中級
- 定義: Scalable Vector Graphics形式での出力。ベクトルデータとしてスケーラブルで編集性が高い。
- 出典: [Google「Nano Banana 3」公開、レイヤー分解や透過背景も可能に　プロのニーズに対応](https://www.itmedia.co.jp/aiplus/article/2612/09/2000003861/)

## ガードレール
- 初出日: 2026-12-09
- レベル: 中級
- 定義: AIモデルの出力を制限・制御するための安全機構。有害なコンテンツ生成やリスク行動を防ぐ仕組み。
- 出典: [Anthropic bans use of Claude to research vulnerabilities in ](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/)

## 暗号アルゴリズム
- 初出日: 2026-12-09
- レベル: 初級
- 定義: データを暗号化・復号化する数学的手法。広く使用されるものにはRSAやAES等がある。
- 出典: [Anthropic bans use of Claude to research vulnerabilities in ](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/)

## ガバナンス
- 初出日: 2026-12-09
- レベル: 中級
- 定義: 企業内における統治・管理体制。AIの安全性、適切な利用を確保するための方針・ルール。
- 出典: [すぐに使える「生成AI社内規定」ひな型を無料公開　AIエージェントを管理できるExcel台帳も](https://atmarkit.itmedia.co.jp/ait/articles/2612/09/news031.html)
