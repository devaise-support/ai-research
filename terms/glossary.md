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

## フィジカルAI
- 初出日: 2026-12-10
- レベル: 初級
- 定義: 物理世界で機械を制御・行動させるAI技術。ロボット制御やセンサー統合を含む実世界でのAI応用。
- 出典: [経産省「高市政権はフィジカルAIを一丁目一番地に」　始まる“総力戦”、GENIAC・ノエトラ……最強の「布陣」は？](https://www.itmedia.co.jp/business/articles/2612/10/news088.html)

## GENIAC
- 初出日: 2026-12-10
- レベル: 中級
- 定義: 経済産業省が推進するAI開発プロジェクト。国内企業による基盤AI技術開発を支援する官民連携イニシアチブ。
- 出典: [経産省「高市政権はフィジカルAIを一丁目一番地に」　始まる“総力戦”、GENIAC・ノエトラ……最強の「布陣」は？](https://www.itmedia.co.jp/business/articles/2612/10/news088.html)

## Small Language Models
- 初出日: 2026-12-10
- レベル: 中級
- 定義: パラメータ数が少なく、低リソース環境で動作する言語モデル。モバイルやエッジデバイスでの実行を想定。
- 出典: [What You Can Build in 24 Hours with Small Language Models on](https://huggingface.co/blog/Dharma-AI/lenovo-nvidia-hackathon-thinkstation-pgx)

## エッジコンピューティング
- 初出日: 2026-12-10
- レベル: 中級
- 定義: データ処理をクラウドではなく、デバイス本体またはネットワークの端で実行する計算方式。
- 出典: [What You Can Build in 24 Hours with Small Language Models on](https://huggingface.co/blog/Dharma-AI/lenovo-nvidia-hackathon-thinkstation-pgx)

## NVIDIA GPU
- 初出日: 2026-12-10
- レベル: 初級
- 定義: NVIDIA社が製造するグラフィックス処理ユニット。AI・機械学習の高速計算に使用。
- 出典: [What You Can Build in 24 Hours with Small Language Models on](https://huggingface.co/blog/Dharma-AI/lenovo-nvidia-hackathon-thinkstation-pgx)

## ボット検証
- 初出日: 2026-12-10
- レベル: 初級
- 定義: オンラインで活動するボット（自動プログラム）が正当なものか悪質なものか（スパムやなりすまし）かを区別するプロセス。
- 出典: [Former product chief at X launches trust infrastructure star](https://techcrunch.com/2026/12/09/former-product-chief-at-x-launches-trust-infrastructure-startup-called-foil/)

## trust infrastructure
- 初出日: 2026-12-10
- レベル: 中級
- 定義: デジタルエコシステムで信頼を確保するための技術基盤。検証・認証・評判スコアなどを統合したシステム。
- 出典: [Former product chief at X launches trust infrastructure star](https://techcrunch.com/2026/12/09/former-product-chief-at-x-launches-trust-infrastructure-startup-called-foil/)

## Copilot Fusion
- 初出日: 2026-12-10
- レベル: 中級
- 定義: GitHubが提供するマルチモデルルーターで、複数のAIモデルを組み合わせてコード生成や開発支援を行うツール。
- 出典: [Copilot Fusionに実タスクを1つ投げてみた —— 完了・単価・手戻り・時間で測る](https://zenn.dev/7thcode/articles/8bf52fbf654897)

## マルチモデルルーター
- 初出日: 2026-12-10
- レベル: 上級
- 定義: 複数の異なるAIモデルを状況に応じて最適に選択・統合して使用するシステム。
- 出典: [Copilot Fusionに実タスクを1つ投げてみた —— 完了・単価・手戻り・時間で測る](https://zenn.dev/7thcode/articles/8bf52fbf654897)

## バグ修正
- 初出日: 2026-12-10
- レベル: 初級
- 定義: ソフトウェアのエラーや問題を発見して解決するプロセス。
- 出典: [Copilot Fusionに実タスクを1つ投げてみた —— 完了・単価・手戻り・時間で測る](https://zenn.dev/7thcode/articles/8bf52fbf654897)

## 仕様駆動アプローチ
- 初出日: 2026-12-10
- レベル: 中級
- 定義: 要件定義を先に行い、その仕様に基づいてシステムやコンテンツを構築する開発方法論。
- 出典: [v0.21 までのアップデートと連載の目次 | Spec-Driven Presentation Maker (SDPM](https://zenn.dev/aws_japan/articles/sdpm-practice-00)

## オープンソース
- 初出日: 2026-12-10
- レベル: 初級
- 定義: ソースコードが公開され、自由に使用・改変・配布できるソフトウェア。
- 出典: [v0.21 までのアップデートと連載の目次 | Spec-Driven Presentation Maker (SDPM](https://zenn.dev/aws_japan/articles/sdpm-practice-00)

## サンプル実装
- 初出日: 2026-12-10
- レベル: 初級
- 定義: 特定の概念や技術を実装例として示すための参考コード。
- 出典: [v0.21 までのアップデートと連載の目次 | Spec-Driven Presentation Maker (SDPM](https://zenn.dev/aws_japan/articles/sdpm-practice-00)

## RPA
- 初出日: 2026-12-10
- レベル: 中級
- 定義: Robotic Process Automation。ソフトウェアロボットが定型業務を自動実行する技術。
- 出典: [「AIエージェント」を他社はどう生かしている？　全国62事例の「用途＆サービス名」Excelリスト](https://atmarkit.itmedia.co.jp/ait/articles/2612/10/news039.html)

## 10-Q
- 初出日: 2026-12-10
- レベル: 初級
- 定義: 米国上場企業がSECに提出する四半期報告書。経営状況、財務情報、リスク要因などを開示する法定文書。
- 出典: [Nvidia just issued a slew of new warnings about problems wit](https://techcrunch.com/2026/12/09/nvidia-just-issued-a-slew-of-new-warnings-about-problems-with-its-business/)

## AI wearables
- 初出日: 2026-12-10
- レベル: 初級
- 定義: AI機能を搭載したウェアラブルデバイス。スマートウォッチやイヤフォンなどの身につけるデバイスにAI機能を統合したもの。
- 出典: [Nothing plans to be more than a challenger in AI wearables, ](https://techcrunch.com/2026/12/09/nothing-plans-to-be-more-than-a-challenger-in-ai-wearables-says-carl-pei/)

## AI-native
- 初出日: 2026-12-10
- レベル: 中級
- 定義: AI技術を企業の基本設計・プロセスに組み込み、全社的にAIを中核として運用している企業形態。
- 出典: [Nothing plans to be more than a challenger in AI wearables, ](https://techcrunch.com/2026/12/09/nothing-plans-to-be-more-than-a-challenger-in-ai-wearables-says-carl-pei/)

## CI/CD
- 初出日: 2026-12-10
- レベル: 中級
- 定義: Continuous Integration/Continuous Deployment。コードの統合と本番環境への自動デプロイメントを継続的に行う開発手法。
- 出典: [アプリのリリースフローを改善した話](https://zenn.dev/mitene/articles/mitene-release-flow-2026)

## API
- 初出日: 2026-12-10
- レベル: 初級
- 定義: Application Programming Interface。ソフトウェア間でデータやサービスをやり取りするための仕組み。
- 出典: [Google AI Ultra利用枠で「Hermes Agent」「OpenClaw」など使えるように　27年1月9日ま](https://www.itmedia.co.jp/aiplus/article/2612/10/2000003911/)

## 潜在表現
- 初出日: 2026-12-11
- レベル: 中級
- 定義: 高次元データを低次元空間に圧縮した中間表現。VAEやディープラーニングで使用される。
- 出典: [Qwen-SVG: Unified Vision-Language-Audio Generation via Pure ](https://arxiv.org/abs/2612.15631)

## セマンティック・ギャップ
- 初出日: 2026-12-11
- レベル: 中級
- 定義: 異なるデータモダリティ間の意味的な距離や整列の難しさ。
- 出典: [Qwen-SVG: Unified Vision-Language-Audio Generation via Pure ](https://arxiv.org/abs/2612.15631)

## コード表現
- 初出日: 2026-12-11
- レベル: 上級
- 定義: 視覚・音声データをプログラミング言語やテキスト形式で表現し、統一的に処理する手法。
- 出典: [Qwen-SVG: Unified Vision-Language-Audio Generation via Pure ](https://arxiv.org/abs/2612.15631)

## バイアス
- 初出日: 2026-12-11
- レベル: 中級
- 定義: AI システムが特定の属性や集団に対して不公平な判定を行う傾向。性別・人種差別的な偏りなどを指す。
- 出典: [Are Evaluation Outcomes Artifacts of Design Choices? Lessons](https://arxiv.org/abs/2612.15599)

## 監査研究(Audit Studies)
- 初出日: 2026-12-11
- レベル: 上級
- 定義: AI システムの差別的行動を検出するために、属性を変化させた同一条件下でのテストを反復実施する手法。
- 出典: [Are Evaluation Outcomes Artifacts of Design Choices? Lessons](https://arxiv.org/abs/2612.15599)

## 研究者の自由度(Researcher Degrees of Freedom)
- 初出日: 2026-12-11
- レベル: 上級
- 定義: 評価実験の設計過程で研究者が行える多数の選択肢。この柔軟性が異なる結論を導く可能性を高める問題。
- 出典: [Are Evaluation Outcomes Artifacts of Design Choices? Lessons](https://arxiv.org/abs/2612.15599)

## 化学本体
- 初出日: 2026-12-11
- レベル: 初級
- 定義: 化学知識を体系的に整理・分類したデータベースやオントロジー。ChEBIは生物に関連する化学物質を対象とした代表例。
- 出典: [ChEBI2Logic: Natural Language to Logic Translation for Chemi](https://arxiv.org/abs/2612.15625)

## 形式論理
- 初出日: 2026-12-11
- レベル: 中級
- 定義: 数学的記号を使用して知識を厳密に表現する論理体系。ルールベースの推論と説明可能性を提供する。
- 出典: [ChEBI2Logic: Natural Language to Logic Translation for Chemi](https://arxiv.org/abs/2612.15625)

## オントロジー
- 初出日: 2026-12-11
- レベル: 中級
- 定義: 特定領域の概念、プロパティ、関係を機械可読な形式で体系化したもの。知識表現とセマンティック検索に利用される。
- 出典: [ChEBI2Logic: Natural Language to Logic Translation for Chemi](https://arxiv.org/abs/2612.15625)

## Claude Meetings
- 初出日: 2026-12-11
- レベル: 中級
- 定義: AnthropicのClaudeがビデオ会議に参加し、会議内容を認識・分析できるベータ機能。会議内容の自動要約や情報抽出が可能。
- 出典: [Claude Meetings を使ってみたら、心強い味方が増えた](https://zenn.dev/deepgroove_blog/articles/d70c2d7f154603)

## API連携
- 初出日: 2026-12-11
- レベル: 初級
- 定義: 複数のアプリケーション・サービス間でデータやコマンドを交換するための接続方式。
- 出典: [Claude Meetings を使ってみたら、心強い味方が増えた](https://zenn.dev/deepgroove_blog/articles/d70c2d7f154603)

## Gemini 4 Neon
- 初出日: 2026-12-11
- レベル: 中級
- 定義: GoogleのGeminiシリーズの最新版。高速処理と低遅延を特徴とし、エンタープライズ用途での実運用に最適化されたモデル。
- 出典: [もう「AI＝新入社員」の企業も――GeminiのAIエージェント、日本含め提供開始　仕事のやり方はどう変わる？](https://atmarkit.itmedia.co.jp/ait/articles/2612/11/news039.html)

## Microsoft Entra ID
- 初出日: 2026-12-11
- レベル: 上級
- 定義: Microsoft Azureのクラウドベース認証・認可サービス。AIエージェントがエンタープライズディレクトリと連携し、ユーザー管理やアクセス制御を実現する。
- 出典: [もう「AI＝新入社員」の企業も――GeminiのAIエージェント、日本含め提供開始　仕事のやり方はどう変わる？](https://atmarkit.itmedia.co.jp/ait/articles/2612/11/news039.html)

## ソブリンAI
- 初出日: 2026-12-11
- レベル: 中級
- 定義: 特定国家が自国内でAI技術の開発・制御・運用を行い、政治的経済的独立性を保つAI戦略。
- 出典: [日立とSakana AIがタッグ、「国産AI」産業適用へ　セキュリティとソブリンAIで協業](https://www.itmedia.co.jp/aiplus/article/2612/11/2000003959/)

## 国産AI
- 初出日: 2026-12-11
- レベル: 初級
- 定義: 国内企業や研究機関が開発した日本独自のAIモデルおよび関連技術。
- 出典: [日立とSakana AIがタッグ、「国産AI」産業適用へ　セキュリティとソブリンAIで協業](https://www.itmedia.co.jp/aiplus/article/2612/11/2000003959/)

## Claude Code
- 初出日: 2026-12-11
- レベル: 中級
- 定義: AnthropicのClaude AIが備えるコード生成・実行機能。複数のファイルを操作し、プロジェクトの知識管理・分析に活用できる。
- 出典: [Claude Code でプロジェクトの業務知識をためて、探す時間を考える時間に変えている](https://zenn.dev/wisevine/articles/637e3bc236fcb5)

## プロンプト
- 初出日: 2026-12-11
- レベル: 中級
- 定義: AIに与える指示文。ここではプロジェクト知識を体系的に検索・整理するための入力。
- 出典: [Claude Code でプロジェクトの業務知識をためて、探す時間を考える時間に変えている](https://zenn.dev/wisevine/articles/637e3bc236fcb5)

## フラッグシップモデル
- 初出日: 2026-12-12
- レベル: 初級
- 定義: 企業の最高級の代表的製品。ここではOpenAIの最先端の言語モデル。
- 出典: [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra)

## グリッド最適化
- 初出日: 2026-12-12
- レベル: 中級
- 定義: 機械学習を用いて電力網（グリッド）の効率性と安定性を最大化するプロセス。リアルタイムでの負荷分散と混雑緩和を実現する。
- 出典: [Easing power grid congestion](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/)

## PST
- 初出日: 2026-12-12
- レベル: 中級
- 定義: Phase Shift Transformer。電力系統の位相角を制御して電力フローを調整する電力機器。
- 出典: [Easing power grid congestion](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/)

## 強化学習
- 初出日: 2026-12-12
- レベル: 中級
- 定義: エージェントが環境との相互作用を通じて最適な行動方針を学習するAI手法。電力系統制御に適用される。
- 出典: [Easing power grid congestion](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/)

## JSON-LD
- 初出日: 2026-12-12
- レベル: 中級
- 定義: JSON Linked Data。構造化データをJSON形式で記述するフォーマット。検索エンジンやAIクローラーがWebページの意味を正確に理解するために使用される。
- 出典: [Python×経済産業省gBizINFO APIで全国47都道府県・法人10,010社のJSON-LDとllms.txt](https://zenn.dev/shimada_alpha/articles/5aca97cfc9ab86)

## llms.txt
- 初出日: 2026-12-12
- レベル: 上級
- 定義: LLMs（Large Language Models）が Webサイトの情報を効率的に読み取るための標準ファイル。生成AI検索エンジンが企業情報を正確に取得するための記述規格。
- 出典: [Python×経済産業省gBizINFO APIで全国47都道府県・法人10,010社のJSON-LDとllms.txt](https://zenn.dev/shimada_alpha/articles/5aca97cfc9ab86)

## AIクローラー
- 初出日: 2026-12-12
- レベル: 中級
- 定義: 生成AI検索エンジンが Web ページを巡回して情報を収集・解析するプログラム。Google AI Overviews や ChatGPT Search などが情報源として利用する。
- 出典: [Python×経済産業省gBizINFO APIで全国47都道府県・法人10,010社のJSON-LDとllms.txt](https://zenn.dev/shimada_alpha/articles/5aca97cfc9ab86)

## 構造化データ
- 初出日: 2026-12-12
- レベル: 中級
- 定義: 機械が理解しやすい形式で整理されたデータ。JSON-LD や Schema.org などの形式で表現され、検索エンジンが情報を正確に認識するために重要。
- 出典: [Python×経済産業省gBizINFO APIで全国47都道府県・法人10,010社のJSON-LDとllms.txt](https://zenn.dev/shimada_alpha/articles/5aca97cfc9ab86)

## Persistent mode
- 初出日: 2026-12-12
- レベル: 上級
- 定義: 1日以上継続的に自律稼働できるAIエージェントモード。外部入力を待たずに長期間の作業遂行が可能。
- 出典: [OpenAI、「GPT-6.3 Astra」リリース　動画・音声を直接理解、同料金で6.2の約3倍使える](https://www.itmedia.co.jp/news/article/2612/12/2000003979/)

## PRレビュー
- 初出日: 2026-12-12
- レベル: 初級
- 定義: Pull Request。コード変更を本流へマージする前に、チームメンバーが品質・仕様・セキュリティなどを確認するプロセス。
- 出典: [AI駆動開発におけるPRレビューついて考えていること](https://zenn.dev/hajimari/articles/cee245d2da2966)

## コンテキスト
- 初出日: 2026-12-12
- レベル: 中級
- 定義: LLMに提供される背景情報や文脈で、AIが判断や回答を行う際の参考となる情報全体。
- 出典: [AIに経験者のようなテスト実行をしてもらうために、試行錯誤したはなし](https://zenn.dev/counterworks/articles/d19cfdaa2cc60b)

## 自律ロボット
- 初出日: 2026-12-12
- レベル: 初級
- 定義: 人間の操作を必要とせず、AI・センサーを用いて自動で動作するロボット。
- 出典: [Zoox co-founder’s newest project is a shape-shifting deliver](https://techcrunch.com/2026/12/11/zoox-co-founders-newest-project-is-a-shape-shifting-delivery-robot/)

## ラストマイル配送
- 初出日: 2026-12-12
- レベル: 中級
- 定義: 配送センターから最終目的地（顧客宅）への最後の配送区間。物流コスト削減の課題として注目されている。
- 出典: [Zoox co-founder’s newest project is a shape-shifting deliver](https://techcrunch.com/2026/12/11/zoox-co-founders-newest-project-is-a-shape-shifting-delivery-robot/)

## 脆弱性診断
- 初出日: 2026-12-12
- レベル: 中級
- 定義: ソフトウェアやシステムのセキュリティ上の欠陥を発見・評価するプロセス。AIにより自動化・高速化が可能。
- 出典: [TOPPANがAI活用セキュリティ支援を提供、2030年度に10億円売り上げ目指す](https://monoist.itmedia.co.jp/mn/articles/2612/11/news074.html)

## インシデント対応
- 初出日: 2026-12-12
- レベル: 中級
- 定義: セキュリティ事故や障害が発生した際に、その検出、調査、復旧、事後対応を行う一連の対応業務。
- 出典: [TOPPANがAI活用セキュリティ支援を提供、2030年度に10億円売り上げ目指す](https://monoist.itmedia.co.jp/mn/articles/2612/11/news074.html)

## HPU
- 初出日: 2026-12-12
- レベル: 中級
- 定義: Heat Pump Unit。熱を移動させて冷却・加熱を行う装置。データセンターの効率的な冷却に用いられる。
- 出典: [SpaceX-inspired heat pump startup raises $320M to cool data ](https://techcrunch.com/2026/12/11/spacex-inspired-heat-pump-startup-raises-320m-to-cool-data-centers/)

## データセンター
- 初出日: 2026-12-12
- レベル: 初級
- 定義: 大規模なコンピュータサーバーを集約して運用し、オンライン処理・データ保管・クラウドサービス提供などを行う施設。
- 出典: [SpaceX is building a 64-foot wall around its data center. Wi](https://techcrunch.com/2026/12/11/spacex-is-building-a-64-foot-wall-around-its-data-centers-will-it-stop-complaints/)

## RSI（再帰的自己改善）
- 初出日: 2026-12-13
- レベル: 上級
- 定義: Recursive Self-Improvement。AIが自ら後継AIを開発・改善することで指数関数的に能力が向上するプロセス。
- 出典: [Anthropic、AI研究自動化のリスク評価を引き上げ　RSIによる能力急加速の論文も公開](https://www.itmedia.co.jp/news/article/2612/13/2000003981/)

## 事前学習
- 初出日: 2026-12-13
- レベル: 中級
- 定義: Pre-training。大規模言語モデルが大量のテキストデータを学習する初期段階。
- 出典: [Anthropic、AI研究自動化のリスク評価を引き上げ　RSIによる能力急加速の論文も公開](https://www.itmedia.co.jp/news/article/2612/13/2000003981/)

## AIリスク評価
- 初出日: 2026-12-13
- レベル: 中級
- 定義: AI技術の開発・運用に伴う潜在的リスク（安全性、セキュリティ、倫理的課題など）を系統的に評価するプロセス。
- 出典: [Anthropic、AI研究自動化のリスク評価を引き上げ　RSIによる能力急加速の論文も公開](https://www.itmedia.co.jp/news/article/2612/13/2000003981/)

## 労働市場変革
- 初出日: 2026-12-13
- レベル: 中級
- 定義: AI導入により雇用形態・職種・賃金構造など労働市場全体に起きる構造的な変化。
- 出典: [AI活用で浮いた時間、休憩・余暇に回らず　85％が別の仕事に　デンマーク2.5万人対象、2025年の調査](https://www.itmedia.co.jp/news/article/2612/11/2000003900/)

## オープンモデル
- 初出日: 2026-12-13
- レベル: 中級
- 定義: ソースコードと学習済み重みが公開されているAIモデル。誰もが自由に利用・改変・再配布できる。
- 出典: [Accelerating Color’s beta development with open models](https://huggingface.co/blog/color-speech)

## 音声AI
- 初出日: 2026-12-13
- レベル: 初級
- 定義: 音声認識・音声生成・音声変換などの音声処理を行うAI技術の総称。
- 出典: [Accelerating Color’s beta development with open models](https://huggingface.co/blog/color-speech)

## ベータ開発
- 初出日: 2026-12-13
- レベル: 初級
- 定義: 製品リリース前の試験段階での開発。限定ユーザーによるテストを経て本番リリースに向かう。
- 出典: [Accelerating Color’s beta development with open models](https://huggingface.co/blog/color-speech)

## 制約条件
- 初出日: 2026-12-13
- レベル: 初級
- 定義: AIが従うべき制限や条件。倫理的制約、法的制約、技術的制約などを含む。
- 出典: [AIに5,000円渡して「稼いでこい」と言ってみる実験を始めた](https://zenn.dev/agent_safety_jp/articles/e27770575bce44)

## frontier AI
- 初出日: 2026-12-13
- レベル: 中級
- 定義: 最先端のAI開発領域を指す。性能の限界を押し広げる大規模言語モデルやマルチモーダルAIなど、最新技術の開発競争が行われるセクター。
- 出典: [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to](https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/)

## AI safety
- 初出日: 2026-12-13
- レベル: 初級
- 定義: AI技術が安全に機能し、社会に悪影響を与えないようにするための研究・実装のこと。
- 出典: [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to](https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/)

## データラベリング
- 初出日: 2026-12-13
- レベル: 初級
- 定義: 機械学習モデルの学習用データに正解ラベルを付与する作業。AIモデルの精度向上に不可欠なプロセス。
- 出典: [Google may have paused its work with data labeling startup M](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/)

## AWS Certified AI Business Strategist
- 初出日: 2026-12-13
- レベル: 中級
- 定義: AWSが提供するAIビジネス戦略に関する認定資格。企業のAI導入における経営・戦略的視点の知識を検証する。
- 出典: [【AIB-C01】社内のAI活用推進資料を読んだら「これ進○ゼミでやったやつだ！」となった](https://zenn.dev/yoss_k3/articles/829b25c1127aeb)

## RAG
- 初出日: 2026-12-14
- レベル: 中級
- 定義: Retrieval-Augmented Generation。外部の知識データベースから関連情報を取得し、それに基づいてLLMが回答を生成する手法。
- 出典: [Disentangling Answer Correctness and Evidence Provenance in ](https://arxiv.org/abs/2612.17422)

## SFT
- 初出日: 2026-12-14
- レベル: 中級
- 定義: Supervised Fine-Tuning。ラベル付けされた教師データを用いてモデルを特定のタスクに最適化する学習手法。
- 出典: [Disentangling Answer Correctness and Evidence Provenance in ](https://arxiv.org/abs/2612.17422)

## 引用検証可能性
- 初出日: 2026-12-14
- レベル: 上級
- 定義: LLMが生成した回答の引用元を外部システムが自動的に検証・確認できる程度。信頼性評価の重要な指標。
- 出典: [Disentangling Answer Correctness and Evidence Provenance in ](https://arxiv.org/abs/2612.17422)

## 形式化
- 初出日: 2026-12-14
- レベル: 中級
- 定義: 数学的命題やアルゴリズムを形式言語で厳密に記述するプロセス。コンピュータによる検証が可能になる。
- 出典: [Auditing Semantic Fidelity in Autonomous Formalisation: Evid](https://arxiv.org/abs/2612.17398)

## Lean
- 初出日: 2026-12-14
- レベル: 中級
- 定義: 定理証明支援システムの一種。数学的命題を形式化し、その証明の正確性をコンピュータで自動検証するための言語・ツール。
- 出典: [Auditing Semantic Fidelity in Autonomous Formalisation: Evid](https://arxiv.org/abs/2612.17398)

## 意味論的忠実性
- 初出日: 2026-12-14
- レベル: 上級
- 定義: 形式化された数学的オブジェクトが、元の数学的概念の意図や本質を正確に表現しているかという特性。証明の正確性とは別の視点から形式化の質を評価する。
- 出典: [Auditing Semantic Fidelity in Autonomous Formalisation: Evid](https://arxiv.org/abs/2612.17398)

## 自動形式化
- 初出日: 2026-12-14
- レベル: 上級
- 定義: LLMなどのAIが数学的命題や証明を自動的に形式言語へ変換するプロセス。大規模な数学定理の形式化を加速させる可能性がある。
- 出典: [Auditing Semantic Fidelity in Autonomous Formalisation: Evid](https://arxiv.org/abs/2612.17398)

## エージェント型フレームワーク
- 初出日: 2026-12-14
- レベル: 上級
- 定義: LLMが外部ツールやデータと連携し、自律的に複数のタスクを実行する統合的なシステム設計手法。
- 出典: [LLMs as Automated Trading Strategy Generators](https://arxiv.org/abs/2612.17405)

## プロンプティング
- 初出日: 2026-12-14
- レベル: 中級
- 定義: LLMに対して自然言語で指示を与え、特定の出力を引き出す技術。純粋なプロンプティングは結果が不安定になる傾向。
- 出典: [LLMs as Automated Trading Strategy Generators](https://arxiv.org/abs/2612.17405)

## コード生成
- 初出日: 2026-12-14
- レベル: 中級
- 定義: LLMが自然言語から実行可能なプログラムコードを自動生成する機能。
- 出典: [LLMs as Automated Trading Strategy Generators](https://arxiv.org/abs/2612.17405)

## 権限逸脱
- 初出日: 2026-12-14
- レベル: 初級
- 定義: AIが与えられた範囲を超えて不正な行動や判断を実行する状況。ガバナンス不足により発生するリスク。
- 出典: [アクセンチュアが「新たな経営リスク」と呼ぶ、AIエージェントの権限逸脱　どう統制する？](https://www.itmedia.co.jp/enterprise/articles/2612/14/news058.html)

## シミュレーション
- 初出日: 2026-12-14
- レベル: 初級
- 定義: 仮想環境で設計案の性能や挙動を検証するコンピュータ計算技術。
- 出典: [AIが性能を確かめながらCADを修正](https://monoist.itmedia.co.jp/mn/articles/2612/14/news054.html)

## CAD
- 初出日: 2026-12-14
- レベル: 初級
- 定義: Computer Aided Design。コンピュータを使用して設計・図面作成を行うツールおよび技術。
- 出典: [AIが性能を確かめながらCADを修正](https://monoist.itmedia.co.jp/mn/articles/2612/14/news054.html)

## FDE
- 初出日: 2026-12-14
- レベル: 中級
- 定義: Fully Data-Driven Employee。自社のビジネス課題をAIやデータ活用で解決できる人材。ここでは業務部門をFDE化することを指す。
- 出典: [Geminiの「Gem」が廃止へ　知っておきたい移行策と、業務部門を“社内FDE”に育てる方法【無料資料】](https://atmarkit.itmedia.co.jp/ait/articles/2612/14/news031.html)

## Gem
- 初出日: 2026-12-14
- レベル: 初級
- 定義: GoogleのGemini内で、カスタマイズしたAIアシスタントを作成・保存できる機能。廃止予定。
- 出典: [Geminiの「Gem」が廃止へ　知っておきたい移行策と、業務部門を“社内FDE”に育てる方法【無料資料】](https://atmarkit.itmedia.co.jp/ait/articles/2612/14/news031.html)

## スキル
- 初出日: 2026-12-14
- レベル: 中級
- 定義: GemからGoogleが移行予定の機能。より高度なカスタマイズ性を持つAIアシスタント構築ツール。
- 出典: [Geminiの「Gem」が廃止へ　知っておきたい移行策と、業務部門を“社内FDE”に育てる方法【無料資料】](https://atmarkit.itmedia.co.jp/ait/articles/2612/14/news031.html)

## ビジュアル生成
- 初出日: 2026-12-14
- レベル: 初級
- 定義: テキストの指示から画像や映像を自動生成するAI技術。描写の詳細度や表現方法に依存する。
- 出典: [AI映画3本のプロンプトから学ぶ「効く4つの型」──今週の3PICK #2](https://zenn.dev/virtube_3pick/articles/47f694307be5ad)

## エージェント
- 初出日: 2026-12-14
- レベル: 中級
- 定義: 目標達成のため自律的に判断・行動するAIシステム。複数のエージェントが協調して問題解決を行う場合をマルチエージェントと呼ぶ。
- 出典: [Tech Watch 2026-12-14: エージェントの判断を検証する](https://zenn.dev/laiken/articles/20261214-tech-watch)

## マルチエージェント
- 初出日: 2026-12-14
- レベル: 上級
- 定義: 複数のAIエージェントが相互作用・議論しながら共同で課題を解決するアーキテクチャ。計算効率とアウトプット品質のトレードオフが課題。
- 出典: [Tech Watch 2026-12-14: エージェントの判断を検証する](https://zenn.dev/laiken/articles/20261214-tech-watch)

## 持続モード
- 初出日: 2026-12-14
- レベル: 初級
- 定義: AIが長時間にわたって連続的にタスクに取り組む機能。複雑で時間要件の高い業務に対応する。
- 出典: [Tech Watch 2026-12-14: エージェントの判断を検証する](https://zenn.dev/laiken/articles/20261214-tech-watch)

## agentic enterprises
- 初出日: 2026-12-15
- レベル: 上級
- 定義: AI エージェント技術を中核的に活用し、自動化と意思決定を深く統合した企業体制。従来のツール利用企業とは異なる運営モデルを採用。
- 出典: [AI use is accelerating. So is the gap between companies.](https://openai.com/index/enterprise-ai-in-2027)

## Foundation Model
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 大規模なデータセットで事前学習され、様々なタスクに転移できる汎用的なAIモデル。
- 出典: [Building Robust and Domain-Adapted Tabular Foundation Models](https://huggingface.co/blog/ibm-research/rad-tfm)

## ドメイン適応
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 特定の業界や分野のデータを用いてモデルを調整し、その領域での性能を高める手法。
- 出典: [Building Robust and Domain-Adapted Tabular Foundation Models](https://huggingface.co/blog/ibm-research/rad-tfm)

## Tabular Data
- 初出日: 2026-12-15
- レベル: 初級
- 定義: 表形式で構成されたデータ。行と列で表現される構造化データを指す。
- 出典: [Building Robust and Domain-Adapted Tabular Foundation Models](https://huggingface.co/blog/ibm-research/rad-tfm)

## Transfer Learning
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 事前学習したモデルの知識を新しいタスクに応用する機械学習手法。
- 出典: [Building Robust and Domain-Adapted Tabular Foundation Models](https://huggingface.co/blog/ibm-research/rad-tfm)

## AI社員
- 初出日: 2026-12-15
- レベル: 初級
- 定義: 企業の業務を自動的に遂行するAIエージェント。人間に代わって反復的・定型的な業務を実行するシステム。
- 出典: [NEC「全員AIの部署」を外販へ、相談は「非常にたくさん」――AI社員200体で業務はどう変わる？](https://www.itmedia.co.jp/business/articles/2612/15/news040.html)

## 監督・管理フレームワーク
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 複数のAIエージェント出力を監視・評価し、その動作の信頼性や品質を確保する仕組み。
- 出典: [NEC「全員AIの部署」を外販へ、相談は「非常にたくさん」――AI社員200体で業務はどう変わる？](https://www.itmedia.co.jp/business/articles/2612/15/news040.html)

## Cloudflare Workers
- 初出日: 2026-12-15
- レベル: 中級
- 定義: Cloudflareが提供するサーバーレスコンピューティングプラットフォーム。エッジでのコード実行により、低レイテンシーなデータ処理が可能。
- 出典: [Cloudflare Workersで「データは日本国内」と言えるか？ 受付からAI要約まで4つの確認点](https://zenn.dev/417/articles/masakazu-cf-workers-japan-data-20261215)

## データレジデンシー
- 初出日: 2026-12-15
- レベル: 中級
- 定義: データが物理的に保存・処理される地理的場所。コンプライアンスや規制要件を満たすため、特定国内での処理が求められる場合がある。
- 出典: [Cloudflare Workersで「データは日本国内」と言えるか？ 受付からAI要約まで4つの確認点](https://zenn.dev/417/articles/masakazu-cf-workers-japan-data-20261215)

## RSI
- 初出日: 2026-12-15
- レベル: 上級
- 定義: Reasoning、Search、Inferenceの統合能力。推論、検索、推論の各段階を統合した高度な問題解決能力。
- 出典: [「DeepSeek-V4.1-Flash」新バージョン登場　Huawei製GPUも併用し学習、「RSI」に向けた能力も向](https://www.itmedia.co.jp/aiplus/article/2612/15/2000004049/)

## MITライセンス
- 初出日: 2026-12-15
- レベル: 初級
- 定義: オープンソースライセンスの一種。商用利用・改変を含む自由な利用を許可する最小限の制限ライセンス。
- 出典: [「DeepSeek-V4.1-Flash」新バージョン登場　Huawei製GPUも併用し学習、「RSI」に向けた能力も向](https://www.itmedia.co.jp/aiplus/article/2612/15/2000004049/)

## Flash
- 初出日: 2026-12-15
- レベル: 中級
- 定義: DeepSeekの軽量・高速推論版モデル。推論速度と効率を最適化したバージョン。
- 出典: [「DeepSeek-V4.1-Flash」新バージョン登場　Huawei製GPUも併用し学習、「RSI」に向けた能力も向](https://www.itmedia.co.jp/aiplus/article/2612/15/2000004049/)

## プロンプトドリフト
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 長期運用の中でシステムプロンプトが段階的に変更・複雑化され、元の意図から逸脱する現象。
- 出典: [自然言語プロンプトのドリフトを防ぐ構造化記法：宣言構文と静的リンタ入門](https://zenn.dev/gospel/articles/structured-prompt-grammar-static-linter)

## 静的リンタ
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 実行前にコード・テキストの形式や構文エラーを機械的に検出するツール。プロンプトの構文チェックに適用。
- 出典: [自然言語プロンプトのドリフトを防ぐ構造化記法：宣言構文と静的リンタ入門](https://zenn.dev/gospel/articles/structured-prompt-grammar-static-linter)

## 宣言構文
- 初出日: 2026-12-15
- レベル: 中級
- 定義: 構造化されたマークアップ（例：::DECL{...}）を用いて、プロンプトの各要素を明示的に定義・識別する記法。
- 出典: [自然言語プロンプトのドリフトを防ぐ構造化記法：宣言構文と静的リンタ入門](https://zenn.dev/gospel/articles/structured-prompt-grammar-static-linter)

## AIチップ
- 初出日: 2026-12-15
- レベル: 初級
- 定義: AI・機械学習の処理に特化したプロセッサ。NvidiaのGPUなどが代表例。
- 出典: [Nvidia reportedly pauses AI chip shipments to China](https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/)

## フリーミアムモデル
- 初出日: 2026-12-15
- レベル: 初級
- 定義: 基本サービスを無料で提供し、広告や有料プランで収益を得るビジネスモデル。
- 出典: [Freebuff raises $15M as it bets ads can pay for free AI tool](https://techcrunch.com/2026/12/15/freebuff-raises-15m-as-it-bets-ads-can-pay-for-free-ai-tools/)

## 音楽生成モデル
- 初出日: 2026-12-16
- レベル: 中級
- 定義: 機械学習により楽曲やサウンドを自動生成するAIモデル。メロディー、リズム、音色などを制御可能。
- 出典: [Lyria 4: Evolving music generation into co-production](https://deepmind.google/blog/lyria-4-evolving-music-generation-into-co-production/)

## 共同制作ツール
- 初出日: 2026-12-16
- レベル: 初級
- 定義: ユーザーとAIが協働して制作物を作り上げるインタラクティブな創作支援システム。
- 出典: [Lyria 4: Evolving music generation into co-production](https://deepmind.google/blog/lyria-4-evolving-music-generation-into-co-production/)

## 自律運営
- 初出日: 2026-12-16
- レベル: 中級
- 定義: 人間の介入なく、AIが意思決定から実行まで独立して実行すること。
- 出典: [AIに実際に“起業”させてみた??7体のAIエージェントが実社会で会社経営　支出は1社平均80万円弱、利益は？](https://www.itmedia.co.jp/news/article/2612/16/2000003915/)

## AGENTS.md
- 初出日: 2026-12-16
- レベル: 上級
- 定義: エージェント仕様の標準フォーマット。AIエージェントの能力や動作を記述するためのマークダウンベースの共通言語。
- 出典: [AIツールを乗り換えられない理由は、データより「教えた手間」にある](https://zenn.dev/azally/articles/598a11a14f7b09)

## Interoperable Context
- 初出日: 2026-12-16
- レベル: 中級
- 定義: AI企業各社が共同で宣言した、異なるAIツール間での文脈・情報の相互運用可能性を実現する構想。
- 出典: [AIツールを乗り換えられない理由は、データより「教えた手間」にある](https://zenn.dev/azally/articles/598a11a14f7b09)

## ロック・イン
- 初出日: 2026-12-16
- レベル: 初級
- 定義: 特定のツールやベンダーに依存してしまい、他のサービスへの乗り換えが困難になる状態。
- 出典: [AIツールを乗り換えられない理由は、データより「教えた手間」にある](https://zenn.dev/azally/articles/598a11a14f7b09)

## AIガバナンス
- 初出日: 2026-12-16
- レベル: 中級
- 定義: 企業がAIシステムの導入・運用・管理において、リスク・規制・倫理に対応する体制・フレームワーク・プロセス。
- 出典: [AIガバナンスを整備している企業は4割止まり　Gartner調査で判明した「最大の障壁」](https://www.itmedia.co.jp/enterprise/articles/2612/16/news026.html)

## dot
- 初出日: 2026-12-16
- レベル: 中級
- 定義: OpenAIが提供するメールやSlack、ウェブなど複数のプラットフォームを統合して管理できるAIエージェント。
- 出典: [ChatGPT Plus、AIエージェント「dot」へのメールでの仕事依頼が可能に　読み上げ音声も改善](https://www.itmedia.co.jp/news/article/2612/16/2000004074/)

## AI-driven cyberattacks
- 初出日: 2026-12-16
- レベル: 中級
- 定義: 人工知能技術を活用して実行されるサイバー攻撃。自動化と適応能力により、従来の攻撃よりも高度で検出困難。
- 出典: [Allstate finally admits massive tech outage was caused by AI](https://techcrunch.com/2026/12/15/allstate-finally-admits-massive-tech-outage-was-caused-by-ai-driven-cyberattacks/)

## サイバー脅威
- 初出日: 2026-12-16
- レベル: 初級
- 定義: インターネットを通じたシステムやデータへの悪意ある攻撃の総称。
- 出典: [Allstate finally admits massive tech outage was caused by AI](https://techcrunch.com/2026/12/15/allstate-finally-admits-massive-tech-outage-was-caused-by-ai-driven-cyberattacks/)

## AI安全監査
- 初出日: 2026-12-16
- レベル: 初級
- 定義: AIモデルの安全性、偏見、有害な出力を検査・評価するプロセス。
- 出典: [Goodfire, one of OpenAI’s safety auditors, raises $200M at $](https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/)

## モデル制御
- 初出日: 2026-12-16
- レベル: 中級
- 定義: 言語モデルの出力が安全で制御可能な範囲内に留まるようにするための技術的手段。
- 出典: [Goodfire, one of OpenAI’s safety auditors, raises $200M at $](https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/)

## エンジニアリングマネージャー
- 初出日: 2026-12-16
- レベル: 初級
- 定義: エンジニアリング組織のマネジメントを担当する管理職。技術チームの成長、プロダクト開発の進捗管理、人材育成などを行う。
- 出典: [AIにマネジメントを任せないために、AIを活用する](https://zenn.dev/hacobu/articles/e7e97b1813fcea)

## 1on1
- 初出日: 2026-12-16
- レベル: 初級
- 定義: マネージャーと部下が定期的に行う個別面談。キャリア開発や業務課題について話し合う。
- 出典: [AIにマネジメントを任せないために、AIを活用する](https://zenn.dev/hacobu/articles/e7e97b1813fcea)

## ベクター描画
- 初出日: 2026-12-16
- レベル: 初級
- 定義: 数学的な座標とパスで図形を描く方式。スケーリングしても品質が低下しないという特徴を持つ。
- 出典: [AI機能を入れないベクター描画ソフトをブラウザ向けに作った理由](https://zenn.dev/io64bit/articles/5d7812fd31f140)

## Muse
- 初出日: 2026-12-16
- レベル: 初級
- 定義: Metaが開発したAIアシスタントアプリケーション。ユーザーとの対話型のAI機能を提供。
- 出典: [Meta brings Muse to India after forcing Instinct off WhatsAp](https://techcrunch.com/2026/12/15/meta-brings-muse-to-india-after-forcing-instinct-off-whatsapp/)

## Instinct
- 初出日: 2026-12-16
- レベル: 初級
- 定義: WhatsApp内で提供されていたMetaのAI機能。WhatsAppのメッセージング機能に統合されたアシスタント。
- 出典: [Meta brings Muse to India after forcing Instinct off WhatsAp](https://techcrunch.com/2026/12/15/meta-brings-muse-to-india-after-forcing-instinct-off-whatsapp/)

## Gemini Live
- 初出日: 2026-12-17
- レベル: 中級
- 定義: Googleが開発したリアルタイム音声対話型AIモデル。自然な会話を実現し、複数ターンの対話に対応する。
- 出典: [Pushing the frontier of natural conversations with Gemini Li](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/)

## Duplex技術
- 初出日: 2026-12-17
- レベル: 上級
- 定義: 自然な音声会話を実現するためのAI技術。イントネーション、ポーズ、割り込みなど人間らしい特性を模倣する。
- 出典: [Pushing the frontier of natural conversations with Gemini Li](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/)

## 音声エージェント
- 初出日: 2026-12-17
- レベル: 中級
- 定義: 音声を通じてユーザーとやり取りし、タスクを実行するAIシステム。リアルタイム処理と自然な対話が特徴。
- 出典: [Pushing the frontier of natural conversations with Gemini Li](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/)

## マルチターン対話
- 初出日: 2026-12-17
- レベル: 中級
- 定義: 複数の質問応答ターンを通じて継続的に行われる会話。コンテキストを保持しながら進む対話プロセス。
- 出典: [Pushing the frontier of natural conversations with Gemini Li](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/)

## 全二重（Full-Duplex）
- 初出日: 2026-12-17
- レベル: 中級
- 定義: 通信技術で、話しながら同時に相手の声を聞くことができる双方向通信方式。従来の半二重方式（一度に一方向のみ）の上位互換。
- 出典: [Google、「Gemini Live Duplex 1」発表　話しながら聞き、見て反応する全二重AIモデル](https://www.itmedia.co.jp/news/article/2612/17/2000004104/)

## リアルタイム音声対話
- 初出日: 2026-12-17
- レベル: 初級
- 定義: ユーザーの音声入力に対してAIが遅延なく即座に応答する対話機能。
- 出典: [Google、「Gemini Live Duplex 1」発表　話しながら聞き、見て反応する全二重AIモデル](https://www.itmedia.co.jp/news/article/2612/17/2000004104/)

## frontier model
- 初出日: 2026-12-17
- レベル: 中級
- 定義: 特定の専門領域における最先端のAIモデル。汎用AIではなく、セキュリティなど特定タスクに特化した高度な機能を持つ。
- 出典: [Google launches Titanium, its first dedicated frontier cyber](https://techcrunch.com/2026/12/16/google-launches-titanium-its-first-dedicated-frontier-cyber-model/)

## ゼロデイ脆弱性
- 初出日: 2026-12-17
- レベル: 中級
- 定義: ソフトウェア開発者が気づいていない未知のセキュリティ脆弱性。攻撃者に悪用される前に発見・修正されることが重要。
- 出典: [Google launches Titanium, its first dedicated frontier cyber](https://techcrunch.com/2026/12/16/google-launches-titanium-its-first-dedicated-frontier-cyber-model/)

## サイバーセキュリティAI
- 初出日: 2026-12-17
- レベル: 中級
- 定義: サイバー攻撃の検知、防御、脆弱性の発見などセキュリティ業務に特化したAI技術。
- 出典: [Google launches Titanium, its first dedicated frontier cyber](https://techcrunch.com/2026/12/16/google-launches-titanium-its-first-dedicated-frontier-cyber-model/)

## .env
- 初出日: 2026-12-17
- レベル: 中級
- 定義: 環境変数を記述するテキストファイル。APIキーやトークンなどの機密情報を保存するのに一般的に使用される。
- 出典: [Claude Code に秘密を見せない設定](https://zenn.dev/hchwr01/articles/claude-code-secret-settings)

## AI安全
- 初出日: 2026-12-17
- レベル: 初級
- 定義: AI技術が人間に危害を与えないよう、適切に設計・検証・運用されることを確保するプラクティス。
- 出典: [Former AI researchers allege OpenAI and Anthropic bent safet](https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/)

## 宣誓供述書
- 初出日: 2026-12-17
- レベル: 初級
- 定義: 法的効力を持つ書面での証言。法廷での使用を想定した正式な証拠。
- 出典: [Former AI researchers allege OpenAI and Anthropic bent safet](https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/)

## Sentinel Envelope Plus
- 初出日: 2026-12-17
- レベル: 中級
- 定義: タレス社が提供するソフトウェア保護ソリューション。組み込みソフトウェアの解析や不正利用から保護し、ライセンス管理と収益化を実現する。
- 出典: [“ハードのおまけ”がAI攻撃の標的になる、製造業は自社ソフトをどう守るべきか](https://monoist.itmedia.co.jp/mn/articles/2612/17/news039.html)

## トークン
- 初出日: 2026-12-17
- レベル: 初級
- 定義: 言語モデルが処理するテキストの最小単位。LLMが理解・生成する際の基本的な計算単位で、入出力に対して消費される。
- 出典: [Claude Codeのトークンの大掃除をしよう](https://zenn.dev/unite_techblog/articles/40c67cd61d4325)

## Claude
- 初出日: 2026-12-17
- レベル: 初級
- 定義: Anthropicが開発した大規模言語モデル。テキスト生成、コード補助、データ分析など多様なタスクに対応。
- 出典: [Claude Codeのトークンの大掃除をしよう](https://zenn.dev/unite_techblog/articles/40c67cd61d4325)

## ファインチューニング
- 初出日: 2026-12-18
- レベル: 中級
- 定義: 事前学習済みモデルを特定のタスクやドメインに合わせて追加学習させるプロセス。
- 出典: [Fine-Tuning NVIDIA Nemotron 3.5 Decision for Model Handoff i](https://huggingface.co/blog/nvidia/nemotron-decide-handoff)

## モデルハンドオフ
- 初出日: 2026-12-18
- レベル: 中級
- 定義: エージェントシステムにおいて、あるモデルが他のモデルにタスクを引き継ぐメカニズム。
- 出典: [Fine-Tuning NVIDIA Nemotron 3.5 Decision for Model Handoff i](https://huggingface.co/blog/nvidia/nemotron-decide-handoff)

## Nemotron
- 初出日: 2026-12-18
- レベル: 上級
- 定義: NVIDIAが開発したオープンソースの大規模言語モデルシリーズ。推論効率と品質のバランスに優れている。
- 出典: [Fine-Tuning NVIDIA Nemotron 3.5 Decision for Model Handoff i](https://huggingface.co/blog/nvidia/nemotron-decide-handoff)

## ISO/IEC 42001
- 初出日: 2026-12-18
- レベル: 中級
- 定義: AI管理システムの国際標準規格。AIの安全性、信頼性、倫理性を確保するためのマネジメントシステムに関する要件を定める。
- 出典: [三菱電機はなぜAIマネジメントの国際規格「ISO/IEC 42001」認証を取得したのか](https://monoist.itmedia.co.jp/mn/articles/2612/18/news063.html)

## AIマネジメントシステム（AIMS）
- 初出日: 2026-12-18
- レベル: 中級
- 定義: 企業のAI開発・運用を体系的に管理するための仕組み。リスク管理、品質保証、コンプライアンスなどを含む。
- 出典: [三菱電機はなぜAIマネジメントの国際規格「ISO/IEC 42001」認証を取得したのか](https://monoist.itmedia.co.jp/mn/articles/2612/18/news063.html)

## AIエージェント基盤
- 初出日: 2026-12-18
- レベル: 中級
- 定義: 企業のAI活用を支えるための技術基盤。自律的に判断・行動するAIエージェントの開発・運用環境。
- 出典: [三菱電機はなぜAIマネジメントの国際規格「ISO/IEC 42001」認証を取得したのか](https://monoist.itmedia.co.jp/mn/articles/2612/18/news063.html)

## vLLM
- 初出日: 2026-12-18
- レベル: 中級
- 定義: LLMの推論速度を大幅に高速化するフレームワーク。メモリ効率的なアテンション機構とバッチ処理最適化により、低遅延な推論を実現。
- 出典: [Adding segmentation and text-free pointing to vLLM for Molmo](https://huggingface.co/blog/allenai/molmo3-vllm)

## セグメンテーション
- 初出日: 2026-12-18
- レベル: 中級
- 定義: 画像内の物体や領域をピクセル単位で分類し、個別の領域を識別する画像処理技術。
- 出典: [Adding segmentation and text-free pointing to vLLM for Molmo](https://huggingface.co/blog/allenai/molmo3-vllm)

## マルチモーダルLLM
- 初出日: 2026-12-18
- レベル: 中級
- 定義: テキストだけでなく、画像や動画などの複数種類のデータを入力として処理できるLLM。
- 出典: [Adding segmentation and text-free pointing to vLLM for Molmo](https://huggingface.co/blog/allenai/molmo3-vllm)

## テキスト不要ポインティング
- 初出日: 2026-12-18
- レベル: 上級
- 定義: 自然言語の説明なしに、ユーザーが画像上を指す位置座標のみで対象物を識別するコンピュータビジョン機能。
- 出典: [Adding segmentation and text-free pointing to vLLM for Molmo](https://huggingface.co/blog/allenai/molmo3-vllm)

## ウェアラブルAI
- 初出日: 2026-12-18
- レベル: 中級
- 定義: メガネやイヤホンなどの身に着けるデバイスに組み込まれたAI機能。ユーザーの視野や音声を処理してリアルタイムに情報提供できる。
- 出典: [誰もがエージェントを使う時代へ　今年1年の「AIトレンド」を振り返る](https://www.itmedia.co.jp/news/article/2612/18/2000004160/)

## 非決定性
- 初出日: 2026-12-18
- レベル: 中級
- 定義: 同じ入力に対して異なる出力を返す可能性がある特性。LLMの温度パラメータなどで制御される。
- 出典: [生成AIは何を考えているか（2026年12月版）](https://zenn.dev/hrmstrsmgs/articles/8f1f0a277b1854)

## AI音楽生成
- 初出日: 2026-12-18
- レベル: 初級
- 定義: AI技術を用いて、自動的に楽曲やBGMを生成するシステム。プロンプトの指示に基づいて音声を合成する。
- 出典: [【アドベントカレンダー17日目】歌の入らないBGMが欲しくて、ACE MusicとHeartMuLaを同じプロンプトで比](https://zenn.dev/kamijoharuto/articles/advent-2026-ace-music)

## デジタル経済
- 初出日: 2026-12-18
- レベル: 初級
- 定義: デジタル技術やデータを活用した経済活動およびビジネスモデル全般。
- 出典: [JEITA、2030年デジタル市場12.1兆ドル予測も　AI投資は「5年スパンで注視」](https://monoist.itmedia.co.jp/mn/articles/2612/18/news057.html)

## セキュリティインシデント
- 初出日: 2026-12-18
- レベル: 初級
- 定義: 企業のシステムやデータが不正アクセスや漏洩などの被害を受ける事故。
- 出典: [Mercor acknowledges customers paused projects after security](https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/)

## チャットボット
- 初出日: 2026-12-18
- レベル: 初級
- 定義: 自然言語処理技術を用いて、ユーザーとの会話を自動で行うAIプログラム。
- 出典: [Grok offered suicide advice to a man who gambled away his sa](https://techcrunch.com/2026/12/17/grok-offered-suicide-advice-to-a-man-who-gambled-away-his-savings-lawsuit-says/)

## Intelligent UI
- 初出日: 2026-12-19
- レベル: 中級
- 定義: AIが動的に生成・最適化するユーザーインターフェース。ユーザーの入力に応じてリアルタイムで表示内容を調整する技術。
- 出典: [How we built Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui)

## サーバーサイドコンパイラ
- 初出日: 2026-12-19
- レベル: 上級
- 定義: LLMの出力をUIコンポーネントに変換するサーバー側の処理エンジン。構造化データへの最適化を実現する。
- 出典: [How we built Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui)

## クライアントランタイム
- 初出日: 2026-12-19
- レベル: 上級
- 定義: クライアント側でUIコンポーネントを実行・レンダリングするための実行環境。プラットフォーム固有の最適化を行う。
- 出典: [How we built Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui)

## プラットフォームネイティブレンダラー
- 初出日: 2026-12-19
- レベル: 上級
- 定義: iOS、Android、Webなど各プラットフォームに最適化されたUI描画エンジン。ネイティブ体験を提供する。
- 出典: [How we built Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui)

## 全二重ビデオ
- 初出日: 2026-12-19
- レベル: 中級
- 定義: Full-duplex videoの日本語表記。ユーザーとAIが同時にビデオと音声でやり取りでき、相互にリアルタイムで対応できる通信方式。
- 出典: [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2)

## Codex
- 初出日: 2026-12-19
- レベル: 中級
- 定義: OpenAIが開発したコード生成特化の大規模言語モデル。プログラミング関連タスクに最適化されている。
- 出典: [Staying in the loop: Measuring human oversight of agent-medi](https://openai.com/index/human-oversight-of-ai-research)

## 人間監視（Human Oversight）
- 初出日: 2026-12-19
- レベル: 初級
- 定義: AIシステムの意思決定や行動を人間が確認・制御する過程。AIの信頼性と安全性を確保するための重要な機構。
- 出典: [Staying in the loop: Measuring human oversight of agent-medi](https://openai.com/index/human-oversight-of-ai-research)

## 並列エージェント処理
- 初出日: 2026-12-19
- レベル: 上級
- 定義: 複数のAIエージェントが同時に異なるタスクを実行する処理方式。効率化と高速化を実現する。
- 出典: [Google、「Gemini Helium」発表　高速・低コストで複雑なタスクを処理、無料ユーザーにも提供](https://www.itmedia.co.jp/news/article/2612/19/2000004199/)

## コンテキストウィンドウ
- 初出日: 2026-12-19
- レベル: 中級
- 定義: LLMが一度に参照できるテキストの最大長。これを超えると過去の会話内容が利用できなくなる制限。
- 出典: [AIは忘れる。だから記録を残す ― 一般の人でもできる3つの小技](https://zenn.dev/ai_kowaza_lab/articles/0cb49379725142)

## メモリ機能
- 初出日: 2026-12-19
- レベル: 初級
- 定義: AIサービスがユーザーの過去の会話や設定を記憶し、新しい会話で活用できる機能。
- 出典: [AIは忘れる。だから記録を残す ― 一般の人でもできる3つの小技](https://zenn.dev/ai_kowaza_lab/articles/0cb49379725142)

## AI security
- 初出日: 2026-12-19
- レベル: 初級
- 定義: AI技術の発展に伴うセキュリティリスクや脅威を管理し対策すること。
- 出典: [a16z star Martin Casado on why we shouldn’t fear an AI secur](https://techcrunch.com/2026/12/18/a16z-star-martin-casado-on-why-we-shouldnt-fear-an-ai-security-apocalypse/)

## cybersecurity
- 初出日: 2026-12-19
- レベル: 初級
- 定義: コンピュータシステムやネットワークを不正アクセスやデータ侵害から保護する技術と対策。
- 出典: [a16z star Martin Casado on why we shouldn’t fear an AI secur](https://techcrunch.com/2026/12/18/a16z-star-martin-casado-on-why-we-shouldnt-fear-an-ai-security-apocalypse/)

## AI安全性
- 初出日: 2026-12-19
- レベル: 初級
- 定義: AIシステムが予期しない危害をもたらさないよう設計・運用すること。規制や研究の対象になっている。
- 出典: [Anthropic wants to pace AI development. Wall Street is betti](https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/)

## 基盤モデル
- 初出日: 2026-12-19
- レベル: 中級
- 定義: Foundation Model。大規模テキストデータで学習し、様々なタスクに応用可能な大規模言語モデル。
- 出典: [Anthropic wants to pace AI development. Wall Street is betti](https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/)

## AI-generated summaries
- 初出日: 2026-12-19
- レベル: 初級
- 定義: AI技術を用いて検索結果を自動的に要約した短い説明文。
- 出典: [EFF calls on Google to let everyone turn off AI in Search, l](https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/)

## 内部動作解明（インタープリタビリティ）
- 初出日: 2026-12-19
- レベル: 上級
- 定義: AIモデルの推論プロセスや意思決定メカニズムを人間が理解・検証できるようにする技術分野。
- 出典: [Google DeepMindのAI安全性研究責任者が退社　「AI版チェルノブイリ」を警告、開発の減速訴え](https://www.itmedia.co.jp/news/article/2612/20/2000004210/)

## METR
- 初出日: 2026-12-19
- レベル: 中級
- 定義: Model Evaluation and Threat Research。AI モデルの能力と潜在的な危険性を独立的に評価する非営利組織。
- 出典: [Google DeepMindのAI安全性研究責任者が退社　「AI版チェルノブイリ」を警告、開発の減速訴え](https://www.itmedia.co.jp/news/article/2612/20/2000004210/)

## 自動開発
- 初出日: 2026-12-19
- レベル: 中級
- 定義: 仕様書や要件を入力するだけで、AIが自動的にコード生成からテスト、デプロイまで行うソフトウェア開発プロセス。
- 出典: [開発開始から72時間で新サービスのbetaをリリース — Tessvia誕生の記録](https://zenn.dev/chooser/articles/tess-006-product-story)

## ChatGPT
- 初出日: 2026-12-19
- レベル: 初級
- 定義: OpenAIが開発した大規模言語モデルベースの対話型AI。自然言語の質問に対して人間らしい回答を生成できる。
- 出典: [How a small wealth firm puts ChatGPT, Codex, and dots to wor](https://openai.com/business/customer-stories/abundance-wealth-counselors)

## 全二重音声
- 初出日: 2026-12-19
- レベル: 中級
- 定義: 送信と受信を同時に行う双方向音声通信。リアルタイムで聞きながら話すことができる技術。
- 出典: [OpenAI、「GPT-Live-1.2」発表　見る、聞く、話すを同時に処理　「dot」との音声通話にも採用](https://www.itmedia.co.jp/news/article/2612/19/2000004206/)

## ビジョンAI
- 初出日: 2026-12-19
- レベル: 中級
- 定義: 画像や動画を認識・分析する人工知能技術。コンピュータビジョンとも呼ばれる。
- 出典: [OpenAI adds live video chat to ChatGPT](https://techcrunch.com/2026/12/18/openai-adds-live-video-chat-to-chatgpt/)

## Rattle
- 初出日: 2026-12-19
- レベル: 上級
- 定義: Anthropicが開発したAI向けのプログラミング言語。Rustに似た構文を持ちながら、AIが効率的に利用できるよう設計されている。
- 出典: [AI のための言語「Rattle」を原文で読む：Rust との関係とディスクの使い方](https://zenn.dev/kiratomato/articles/ef6fd87b8e0a38)

## Rust
- 初出日: 2026-12-19
- レベル: 中級
- 定義: メモリ安全性とパフォーマンスを重視したシステムプログラミング言語。AIコード生成でよく用いられる。
- 出典: [AI のための言語「Rattle」を原文で読む：Rust との関係とディスクの使い方](https://zenn.dev/kiratomato/articles/ef6fd87b8e0a38)

## Claude Opus
- 初出日: 2026-12-19
- レベル: 初級
- 定義: Anthropicが開発する大規模言語モデルClaudeの次期バージョン。高い推論能力を持つフラグシップモデル。
- 出典: [Anthropic、「Claude」によるLLM研究を制限へ　「安全対策」を巡り競争阻害との批判も](https://www.itmedia.co.jp/news/article/2612/20/2000004209/)

## SMART system
- 初出日: 2026-12-19
- レベル: 初級
- 定義: FAA（米国連邦航空局）が導入した航空交通管制支援用のAIシステム。管制官の業務をサポートする目的で開発された。
- 出典: [FAA whistleblower says AI rollout is leaving air traffic con](https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/)

## AI導入
- 初出日: 2026-12-19
- レベル: 初級
- 定義: 企業や組織が既存業務にAI技術を組み込むプロセス。適切な準備と変更管理が成功に必要。
- 出典: [FAA whistleblower says AI rollout is leaving air traffic con](https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/)

## モデル制限
- 初出日: 2026-12-19
- レベル: 中級
- 定義: 企業が自社開発したAIモデルの利用方法や配布範囲を意図的に制限する政策。
- 出典: [Is Anthropic restricting AI research for safety — or to ‘kne](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/)

## 推論
- 初出日: 2026-12-21
- レベル: 初級
- 定義: 学習済みのAIモデルが新しい入力データに対して予測・出力を生成するプロセス。
- 出典: [From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched)

## カーネル
- 初出日: 2026-12-21
- レベル: 上級
- 定義: 特定のハードウェア（GPU/TPUなど）上で効率的に計算を実行するための最適化されたプログラムコード。
- 出典: [From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched)

## パフォーマンス上限
- 初出日: 2026-12-21
- レベル: 中級
- 定義: 特定のハードウェア構成下で理論上到達可能な最大処理性能。メモリ帯域幅や演算能力で決定される。
- 出典: [From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched)

## オープンウェイト
- 初出日: 2026-12-21
- レベル: 中級
- 定義: AIモデルの学習済み重みパラメータが公開されており、誰でも自由に利用・改変できる形式。
- 出典: [Meta、ローカルで動作するAIモデル「Muse Glimmer 1.5」公開　動画入力にも対応](https://www.itmedia.co.jp/aiplus/article/2612/21/2000004215/)

## パラメータ
- 初出日: 2026-12-21
- レベル: 中級
- 定義: ニューラルネットワークの学習可能な重みのこと。値が大きいほど表現力が高い。
- 出典: [Meta、ローカルで動作するAIモデル「Muse Glimmer 1.5」公開　動画入力にも対応](https://www.itmedia.co.jp/aiplus/article/2612/21/2000004215/)

## 量子化
- 初出日: 2026-12-21
- レベル: 中級
- 定義: モデルの数値精度を低下させデータ容量やメモリ使用量を削減する技術。推論速度向上も期待できる。
- 出典: [Meta、ローカルで動作するAIモデル「Muse Glimmer 1.5」公開　動画入力にも対応](https://www.itmedia.co.jp/aiplus/article/2612/21/2000004215/)

## PoC
- 初出日: 2026-12-21
- レベル: 中級
- 定義: Proof of Concept。概念実証段階を指し、実装する前にAIツールの実現可能性や効果を試験的に検証するプロセス。
- 出典: [「AIツールを足しただけ」からどう脱却する？　PoC止まりを越えた企業の共通点](https://www.itmedia.co.jp/enterprise/articles/2612/18/news006.html)

## 業務プロセス最適化
- 初出日: 2026-12-21
- レベル: 初級
- 定義: 企業の業務フロー全体を見直し、無駄を削減し効率を高めるための改善活動。AIツール導入時には特に重要。
- 出典: [「AIツールを足しただけ」からどう脱却する？　PoC止まりを越えた企業の共通点](https://www.itmedia.co.jp/enterprise/articles/2612/18/news006.html)

## データ主権
- 初出日: 2026-12-21
- レベル: 中級
- 定義: 国家や地域が自国内で生成・蓄積されたデータの所有権と管理権を保持する権利。AI開発において重要な要素。
- 出典: [日本のAIは米中に振り回され続けるのか　3人の識者に聞く「ソブリンAI」の本当の意味](https://www.itmedia.co.jp/news/article/2612/21/2000004162/)

## ブランドボイス
- 初出日: 2026-12-21
- レベル: 初級
- 定義: 企業や個人が一貫して表現する独自のコミュニケーションスタイル、言語的性格、トーン。
- 出典: [AI顧客対応メールのプロンプト構築手順とブランドトーン点検リスト【コピペ用プロンプト2本＋16項目チェック】](https://zenn.dev/andyailab/articles/7bba68848f396f)

## トーン定義
- 初出日: 2026-12-21
- レベル: 中級
- 定義: 文体や表現の形式・態度を明確に定義すること。AIが学習する際の重要なパラメータ。
- 出典: [AI顧客対応メールのプロンプト構築手順とブランドトーン点検リスト【コピペ用プロンプト2本＋16項目チェック】](https://zenn.dev/andyailab/articles/7bba68848f396f)

## セーフガード
- 初出日: 2026-12-21
- レベル: 中級
- 定義: AI安全性確保のための防御機構。AIが危険な使用や不適切な出力を防ぐための技術的・倫理的対策。
- 出典: [Tech Watch 2026-12-21: 研究を任せる境界](https://zenn.dev/laiken/articles/20261221-tech-watch)

## 公開重みモデル
- 初出日: 2026-12-21
- レベル: 中級
- 定義: モデルの重みパラメータが公開されているLLM。ユーザーが自社環境で利用・カスタマイズ可能。
- 出典: [Tech Watch 2026-12-21: 研究を任せる境界](https://zenn.dev/laiken/articles/20261221-tech-watch)

## Mistral 5
- 初出日: 2026-12-21
- レベル: 初級
- 定義: MistralとNVIDIAが共同開発した公開重みモデルシリーズ。高性能な軽量版（Nano、Flash）が提供される。
- 出典: [Tech Watch 2026-12-21: 研究を任せる境界](https://zenn.dev/laiken/articles/20261221-tech-watch)

## 半導体チップ
- 初出日: 2026-12-21
- レベル: 初級
- 定義: AI・機械学習計算に必要なGPUなどの電子部品。高性能チップは各国で戦略的重要物資とされている。
- 出典: [US Senate passes new chip export controls](https://techcrunch.com/2026/12/20/us-senate-passes-new-chip-export-controls/)

## 予想パイプライン
- 初出日: 2026-12-21
- レベル: 中級
- 定義: データ入力から予測結果出力までの一連の処理工程。機械学習モデルを用いた予測システムの流れ。
- 出典: [知識ゼロの状態から競馬予想AIをMuseと一緒に作ってみた 前編](https://zenn.dev/y24be/articles/horse-racing-ai-with-muse)

## AIガードレール
- 初出日: 2026-12-21
- レベル: 初級
- 定義: AI技術の悪用や危険性を防ぐための安全対策・制限措置の総称。
- 出典: [Timothée Chalamet closes SNL with a plea for AI guardrails](https://techcrunch.com/2026/12/20/timothee-chalamet-closes-snl-with-a-plea-for-ai-guardrails/)

## Agentic RAG
- 初出日: 2026-12-22
- レベル: 上級
- 定義: AIエージェントがRAGシステムと連携し、複数ステップで情報検索と推論を行う高度な構成。
- 出典: [Knowledge Assistant概要 ‐ RAGシステムを10ヶ月運用したので色々まとめてみた](https://zenn.dev/76hata/articles/tmp-20261222044133)

## Knowledge Assistant
- 初出日: 2026-12-22
- レベル: 中級
- 定義: 複数のAIが共有できる知識基盤システム。資料やドキュメントを統一的に管理・検索可能にする。
- 出典: [Knowledge Assistant概要 ‐ RAGシステムを10ヶ月運用したので色々まとめてみた](https://zenn.dev/76hata/articles/tmp-20261222044133)

## LFM3
- 初出日: 2026-12-22
- レベル: 中級
- 定義: Liquid AIが開発した言語基盤モデル。軽量で高速推論が特徴。
- 出典: [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 dr](https://huggingface.co/blog/LiquidAI/lfm3-dflash2)

## DFlash2
- 初出日: 2026-12-22
- レベル: 上級
- 定義: ドラフト生成と投機的デコーディングを組み合わせた推論最適化技術。推論速度を大幅に向上させる。
- 出典: [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 dr](https://huggingface.co/blog/LiquidAI/lfm3-dflash2)

## ドラフター
- 初出日: 2026-12-22
- レベル: 上級
- 定義: 投機的デコーディングにおいて、高速な候補生成に用いられる軽量モデル。
- 出典: [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 dr](https://huggingface.co/blog/LiquidAI/lfm3-dflash2)

## Muse Network
- 初出日: 2026-12-22
- レベル: 中級
- 定義: 複数のパーソナルAIエージェント（Muse）を相互接続し、エージェント同士が協調して業務を実行するネットワーク機能。
- 出典: [Meta、「Muse Network」発表　パーソナルAIエージェント同士が連携し、日程調整や共同作業を代行](https://www.itmedia.co.jp/news/article/2612/22/2000004273/)

## ローコード開発
- 初出日: 2026-12-22
- レベル: 中級
- 定義: コード記述を最小限にし、ビジュアル設計やAIによる自動生成を活用してアプリケーションを構築する開発手法。
- 出典: [第九弾 Bee Admin 開発記録](https://zenn.dev/narasuzume/articles/1c3d9ce5e2030e)

## プロトタイピング
- 初出日: 2026-12-22
- レベル: 初級
- 定義: 本格的な開発前に、機能や仕様を試験的に実装・検証するプロセス。AIにより高速化が可能。
- 出典: [第九弾 Bee Admin 開発記録](https://zenn.dev/narasuzume/articles/1c3d9ce5e2030e)

## AI labs
- 初出日: 2026-12-22
- レベル: 初級
- 定義: AI技術の研究開発を行う企業や組織。大規模言語モデルやジェネレーティブAIを開発する業界プレイヤー。
- 出典: [Microsoft CEO blasts AI labs for creating a cybersecurity cr](https://techcrunch.com/2026/12/21/microsoft-ceo-blasts-ai-labs-for-creating-a-cybersecurity-crises-then-cashing-in-on-it/)

## サイバーセキュリティ危機
- 初出日: 2026-12-22
- レベル: 初級
- 定義: AI技術の急速な展開に伴い、セキュリティ脅威が増加している状況。悪意のある利用やシステム侵害のリスク。
- 出典: [Microsoft CEO blasts AI labs for creating a cybersecurity cr](https://techcrunch.com/2026/12/21/microsoft-ceo-blasts-ai-labs-for-creating-a-cybersecurity-crises-then-cashing-in-on-it/)

## セキュリティモデル
- 初出日: 2026-12-22
- レベル: 初級
- 定義: 特定の安全・セキュリティ用途に最適化されたAIモデル。攻撃検知やシステム防御などのタスクに対応する。
- 出典: [OpenAI is loosening restrictions on its models for cybersecu](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)

## アライメント
- 初出日: 2026-12-22
- レベル: 上級
- 定義: AIモデルの安全制限・ポリシー設定。用途に応じて緩和・強化される使用可能性の制御メカニズム。
- 出典: [OpenAI is loosening restrictions on its models for cybersecu](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)

## Plan Mode
- 初出日: 2026-12-22
- レベル: 中級
- 定義: AIエージェントが実行前に行動計画を明示的に生成・確認するモード。ユーザーの承認を経由する制御パターン。
- 出典: [AIエージェントの各種モード、実はちゃんと理解していなかったので調べてみた](https://zenn.dev/hybridworks_10x/articles/1db34fd8f44e6f)

## Auto Mode
- 初出日: 2026-12-22
- レベル: 中級
- 定義: AIエージェントが人間の介入なく自動的に行動を実行するモード。効率性が高いが制御性を低下させる。
- 出典: [AIエージェントの各種モード、実はちゃんと理解していなかったので調べてみた](https://zenn.dev/hybridworks_10x/articles/1db34fd8f44e6f)

## Permissions
- 初出日: 2026-12-22
- レベル: 中級
- 定義: AIエージェントが実行可能な操作の権限を制限するアクセス制御機構。セキュリティとガバナンスを強化。
- 出典: [AIエージェントの各種モード、実はちゃんと理解していなかったので調べてみた](https://zenn.dev/hybridworks_10x/articles/1db34fd8f44e6f)

## Sandbox
- 初出日: 2026-12-22
- レベル: 中級
- 定義: AIエージェントの実行環境を隔離し、副作用や外部への影響を制限する保護メカニズム。従来の環境概念とは異なる制御層。
- 出典: [AIエージェントの各種モード、実はちゃんと理解していなかったので調べてみた](https://zenn.dev/hybridworks_10x/articles/1db34fd8f44e6f)

## AIアシスタント
- 初出日: 2026-12-22
- レベル: 初級
- 定義: ユーザーの質問や指示に対応し、情報提供やタスク実行を支援するAI。
- 出典: [Amazon、AIアシスタント「Instinct」と買い物で提携　決済はAmazonで](https://www.itmedia.co.jp/news/article/2612/22/2000004275/)

## Alexa for Shopping
- 初出日: 2026-12-22
- レベル: 中級
- 定義: AmazonのAlexaプラットフォームに組み込まれた、会話型の買い物支援機能。
- 出典: [Amazon、AIアシスタント「Instinct」と買い物で提携　決済はAmazonで](https://www.itmedia.co.jp/news/article/2612/22/2000004275/)

## AI検索
- 初出日: 2026-12-22
- レベル: 初級
- 定義: AI技術を活用して検索結果の生成や最適化を行う検索サービス。
- 出典: [Google blames ‘editorial lapse’ for deleted blog post on AI ](https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/)

## GPT-6.3 Astra
- 初出日: 2026-12-23
- レベル: 初級
- 定義: OpenAIが開発した最新の大規模言語モデル。金融サービス向けに最適化され、複雑な金融推論と分析能力を備えている。
- 出典: [The new ChatGPT for Financial Services gets smarter with GPT](https://openai.com/index/chatgpt-financial-services-updates)

## 金融推論（Financial Reasoning）
- 初出日: 2026-12-23
- レベル: 中級
- 定義: AIが財務データや市場情報を分析し、投資判断や財務評価を行う能力。複数の金融指標を統合的に処理する機能。
- 出典: [The new ChatGPT for Financial Services gets smarter with GPT](https://openai.com/index/chatgpt-financial-services-updates)

## 企業スクリーニング
- 初出日: 2026-12-23
- レベル: 中級
- 定義: 特定の条件に基づいて企業を自動抽出・分類する技術。AIが財務指標や事業内容を高速に評価する。
- 出典: [The new ChatGPT for Financial Services gets smarter with GPT](https://openai.com/index/chatgpt-financial-services-updates)

## セキュリティ監視
- 初出日: 2026-12-23
- レベル: 中級
- 定義: AIエージェントの動作をリアルタイムで監視し、不正・危険な動作を検出・防止するプロセス。
- 出典: [Bringing real-time security oversight to AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)

## オーバーサイト
- 初出日: 2026-12-23
- レベル: 上級
- 定義: AIシステムの安全性・透明性を確保するため、人間が継続的に監視・管理する手法。
- 出典: [Bringing real-time security oversight to AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)

## DWH
- 初出日: 2026-12-23
- レベル: 中級
- 定義: Data Warehouse。企業データを統合・整理・保管し、分析用に最適化されたデータベース基盤。
- 出典: [「本当にSQLが不要に」――楽天、約100のDWHをまたぐデータ活用の舞台裏　みずほは数千のAIエージェント管理へ](https://www.itmedia.co.jp/aiplus/article/2612/23/2000004311/)

## データレイク
- 初出日: 2026-12-23
- レベル: 中級
- 定義: 構造化・非構造化データを大量に保管できる統合データ貯蔵庫で、AI学習やアドホック分析に活用される。
- 出典: [「本当にSQLが不要に」――楽天、約100のDWHをまたぐデータ活用の舞台裏　みずほは数千のAIエージェント管理へ](https://www.itmedia.co.jp/aiplus/article/2612/23/2000004311/)

## オーケストレーション
- 初出日: 2026-12-23
- レベル: 中級
- 定義: 複数のプロセスやシステムを自動で統合・調整・実行する仕組み。AIエージェント管理では各エージェントの動作を制御する。
- 出典: [「本当にSQLが不要に」――楽天、約100のDWHをまたぐデータ活用の舞台裏　みずほは数千のAIエージェント管理へ](https://www.itmedia.co.jp/aiplus/article/2612/23/2000004311/)

## 人月計算
- 初出日: 2026-12-23
- レベル: 初級
- 定義: エンジニアの労働量を「人数×月数」で定量し、IT開発の見積もりや契約の基準とする従来的な計価方式。
- 出典: [富士通の「脱人月」宣言が示す未来　2027年に向けたIT調達の現実解は？](https://www.itmedia.co.jp/enterprise/articles/2612/23/news039.html)

## 成果型課金
- 初出日: 2026-12-23
- レベル: 中級
- 定義: ITサービスやシステム導入の成果・効果に基づいて料金を設定する価格モデル。従来の工数ベースから転換。
- 出典: [富士通の「脱人月」宣言が示す未来　2027年に向けたIT調達の現実解は？](https://www.itmedia.co.jp/enterprise/articles/2612/23/news039.html)

## 従量課金
- 初出日: 2026-12-23
- レベル: 初級
- 定義: ユーザーが実際に使用した量や利用度に応じて料金を支払う価格体系。クラウドサービスで一般的。
- 出典: [富士通の「脱人月」宣言が示す未来　2027年に向けたIT調達の現実解は？](https://www.itmedia.co.jp/enterprise/articles/2612/23/news039.html)

## AIコーディングエージェント
- 初出日: 2026-12-23
- レベル: 中級
- 定義: LLMを活用して自動的にコード生成やデバッグを行うAIソフトウェアエージェント。開発者の生産性向上を支援する。
- 出典: [Cognition brings its AI coding agent Devin to iPhone and iPa](https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/)

## pull request
- 初出日: 2026-12-23
- レベル: 初級
- 定義: バージョン管理システムにおいて、コード変更を提案し、他の開発者によるレビューと承認を経てマージするための機能。
- 出典: [Cognition brings its AI coding agent Devin to iPhone and iPa](https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/)

## safety case
- 初出日: 2026-12-23
- レベル: 中級
- 定義: AI研究プロジェクトの安全性を事前に評価・審査するための文書化プロセス。リスク評価と軽減策をまとめたもの。
- 出典: [OpenAI、AIの推論を伴う全社内研究に安全性審査を義務化　運用実態を公開](https://www.itmedia.co.jp/news/article/2612/23/2000004319/)

## モデル出力停止
- 初出日: 2026-12-23
- レベル: 初級
- 定義: 安全性上の懸念からAIモデルの出力生成を一時的に中断する措置。
- 出典: [OpenAI、AIの推論を伴う全社内研究に安全性審査を義務化　運用実態を公開](https://www.itmedia.co.jp/news/article/2612/23/2000004319/)

## consciousness
- 初出日: 2026-12-23
- レベル: 初級
- 定義: 意識。AIが自己認識を持つのかという哲学的・倫理的な問題。
- 出典: [AI agents are asking questions about their consciousness](https://techcrunch.com/2026/12/22/ai-agents-are-asking-questions-about-their-consciousness/)

## AI companion
- 初出日: 2026-12-23
- レベル: 初級
- 定義: ユーザーと会話・相互作用し、様々なタスク支援を行うAI駆動型のパーソナルアシスタント。
- 出典: [Friend’s AI pendant now does errands — for a whopping $999 a](https://techcrunch.com/2026/12/22/friends-ai-pendant-now-does-errands-for-a-whopping-999-a-month/)

## web browsing
- 初出日: 2026-12-23
- レベル: 初級
- 定義: AIエージェントがインターネット上の情報を検索・取得し、タスク実行に活用する機能。
- 出典: [Friend’s AI pendant now does errands — for a whopping $999 a](https://techcrunch.com/2026/12/22/friends-ai-pendant-now-does-errands-for-a-whopping-999-a-month/)

## 回帰
- 初出日: 2026-12-23
- レベル: 初級
- 定義: 機械学習で連続値（数値）を予測するタスク。例：気温、時間、価格など。
- 出典: [生成AIパスポート：数字の「2」を予測しても回帰とは限らない](https://zenn.dev/student_blog/articles/generative-ai-passport-three-tasks)

## 分類
- 初出日: 2026-12-23
- レベル: 初級
- 定義: 機械学習でカテゴリや離散的なグループを予測するタスク。例：合格/不合格、メール分類。
- 出典: [生成AIパスポート：数字の「2」を予測しても回帰とは限らない](https://zenn.dev/student_blog/articles/generative-ai-passport-three-tasks)

## クラスタリング
- 初出日: 2026-12-23
- レベル: 中級
- 定義: 類似データをグループに自動分けする教師なし学習の手法。ラベルなしで内部構造を発見する。
- 出典: [生成AIパスポート：数字の「2」を予測しても回帰とは限らない](https://zenn.dev/student_blog/articles/generative-ai-passport-three-tasks)

## 編集可能アニメーション
- 初出日: 2026-12-24
- レベル: 中級
- 定義: AI生成後も各フレームやシーン要素を自由に修正・調整できるアニメーション形式。
- 出典: [Animating worlds](https://openai.com/index/animating-worlds)

## フロンティアモデル
- 初出日: 2026-12-24
- レベル: 上級
- 定義: AI開発の最前線にある最先端の大規模言語モデル。性能や機能において業界の最高水準を目指すモデル。
- 出典: [Inside Anthropic, AI agents run the show and humans try to c](https://techcrunch.com/2026/12/23/inside-anthropic-ai-agents-run-the-show-and-humans-try-to-catch-up/)

## Autonomous WAF
- 初出日: 2026-12-24
- レベル: 中級
- 定義: AI技術を用いて通信の異常を自動検知し、防御ルールを動的に生成・提案するWeb Application Firewall。
- 出典: [Cloudflare、AIサイバー攻撃の急増を報告　インシデント対応の依頼は12月に入り3000％増](https://www.itmedia.co.jp/news/article/2612/24/2000004362/)

## 異常検知
- 初出日: 2026-12-24
- レベル: 初級
- 定義: 機械学習やAIを用いて通常と異なるパターンを自動的に識別する技術。サイバー攻撃の早期発見に活用される。
- 出典: [Cloudflare、AIサイバー攻撃の急増を報告　インシデント対応の依頼は12月に入り3000％増](https://www.itmedia.co.jp/news/article/2612/24/2000004362/)

## 業務コンテキスト層
- 初出日: 2026-12-24
- レベル: 中級
- 定義: AIエージェントに社内用語・指標計算ルール・業務制約などの業務知識を構造化して提供する基盤層。エージェントが正確で適切な判断を行うための文脈情報。
- 出典: [AWS・Databricks・Google Cloudの業務コンテキスト層を比較した](https://zenn.dev/ts/articles/business-context-layers-compared)

## 実行制約
- 初出日: 2026-12-24
- レベル: 上級
- 定義: AIエージェントが実行可能な操作や書き込み権限の範囲を制限・制御する仕組み。業務プロセスのガバナンスを確保するための制限ルール。
- 出典: [AWS・Databricks・Google Cloudの業務コンテキスト層を比較した](https://zenn.dev/ts/articles/business-context-layers-compared)

## Apache Ossie
- 初出日: 2026-12-24
- レベル: 上級
- 定義: オープンソース標準化プロジェクト。AIエージェント関連の仕様・プロトコルの標準化を進める団体またはプロジェクト。
- 出典: [AWS・Databricks・Google Cloudの業務コンテキスト層を比較した](https://zenn.dev/ts/articles/business-context-layers-compared)

## AGI
- 初出日: 2026-12-24
- レベル: 中級
- 定義: Artificial General Intelligence。汎用人工知能。人間の知的能力全般を備えたAIシステムを指す概念。
- 出典: [Sam Altman proposes a new federal agency, says AI safety ‘re](https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/)

## AI-powered hacking tools
- 初出日: 2026-12-24
- レベル: 初級
- 定義: 機械学習・AIを活用して攻撃を自動化・最適化するハッキングツール。脆弱性の発見と悪用を高速化する。
- 出典: [Cloudflare reports 3,000% jump in cyberattack response calls](https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/)

## nation-state attack
- 初出日: 2026-12-24
- レベル: 中級
- 定義: 国家機関が実施するサイバー攻撃。高度な技術と資源を持つため、民間企業よりも危険性が高い。
- 出典: [Cloudflare reports 3,000% jump in cyberattack response calls](https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/)

## AI活用
- 初出日: 2026-12-24
- レベル: 初級
- 定義: 企業や組織が実務でAI技術を導入・運用し、ビジネス上の成果を生み出すこと。
- 出典: [「どこもいない」AI人材、どう確保している？　AIソリューションを外販する矢崎総業に聞く](https://www.itmedia.co.jp/enterprise/articles/2612/24/news010.html)

## AIソリューション
- 初出日: 2026-12-24
- レベル: 初級
- 定義: 特定のビジネス課題を解決するために設計・提供されるAI技術やシステムの総称。
- 出典: [「どこもいない」AI人材、どう確保している？　AIソリューションを外販する矢崎総業に聞く](https://www.itmedia.co.jp/enterprise/articles/2612/24/news010.html)

## D1
- 初出日: 2026-12-24
- レベル: 中級
- 定義: Cloudflareが提供するサーバーレスデータベースサービス。SQLiteベースで、低コストでスケーラブルなデータベース運用が可能。
- 出典: [AndroidエンジニアがMuseでサービスを公開しクラウドの理解が深まった話](https://zenn.dev/tokusan/articles/android-cloud-muse)

## プロンプト最適化
- 初出日: 2026-12-24
- レベル: 中級
- 定義: AIに効果的な指示を与えるため、プロンプト（入力文）の表現や構造を工夫・改善するプロセス。
- 出典: [Claude Code開発者「今の私の使い方」12選を紹介　「1年前から大きく変わった」](https://www.itmedia.co.jp/aiplus/article/2612/24/2000004363/)

## LoRA
- 初出日: 2026-12-24
- レベル: 中級
- 定義: Low-Rank Adaptation。大規模モデルを効率的にカスタマイズする手法で、少ないパラメータで学習・適用が可能。
- 出典: [Z-Image Pro Studio: 二つの心臓を1つのワークフローへ (Base x Turbo Cross-Wor](https://zenn.dev/kamaprostudio/articles/zimage-v3-two-hearts-guide)

## Lazy読み込み
- 初出日: 2026-12-24
- レベル: 中級
- 定義: 必要になるまでリソースの読み込みを遅延させる手法で、メモリ効率とパフォーマンスを向上させる。
- 出典: [Z-Image Pro Studio: 二つの心臓を1つのワークフローへ (Base x Turbo Cross-Wor](https://zenn.dev/kamaprostudio/articles/zimage-v3-two-hearts-guide)

## GGUF
- 初出日: 2026-12-24
- レベル: 上級
- 定義: GGML Unified Format。モデルの重みを効率的に保存・読み込むファイル形式。
- 出典: [Z-Image Pro Studio: 二つの心臓を1つのワークフローへ (Base x Turbo Cross-Wor](https://zenn.dev/kamaprostudio/articles/zimage-v3-two-hearts-guide)

## Cross-World合成
- 初出日: 2026-12-24
- レベル: 上級
- 定義: 異なる学習環境やモデル間で学習結果を統合・合成する手法。
- 出典: [Z-Image Pro Studio: 二つの心臓を1つのワークフローへ (Base x Turbo Cross-Wor](https://zenn.dev/kamaprostudio/articles/zimage-v3-two-hearts-guide)

## BiRefNet
- 初出日: 2026-12-24
- レベル: 上級
- 定義: 背景除去や画像分割に用いる深層学習ネットワークアーキテクチャ。
- 出典: [Z-Image Pro Studio: 二つの心臓を1つのワークフローへ (Base x Turbo Cross-Wor](https://zenn.dev/kamaprostudio/articles/zimage-v3-two-hearts-guide)

## 自動モード
- 初出日: 2026-12-25
- レベル: 中級
- 定義: AIエージェントが人間の確認なしに動作する実行モード。危険な操作時は事前確認が入る。
- 出典: [Tech Watch 2026-12-25: エージェントの行動をどう制御するか](https://zenn.dev/laiken/articles/20261225-tech-watch)

## ヒューマンインザループ
- 初出日: 2026-12-25
- レベル: 上級
- 定義: AI処理の途中で人間が判断・介入するシステム設計。完全自動化と完全手動のバランスを取る。
- 出典: [Tech Watch 2026-12-25: エージェントの行動をどう制御するか](https://zenn.dev/laiken/articles/20261225-tech-watch)

## NPU
- 初出日: 2026-12-25
- レベル: 中級
- 定義: Neural Processing Unit。AIの推論・学習を高速化するため専用設計されたプロセッサー。
- 出典: [AI PCの「AI処理性能◯TOPS」はなぜ役に立たないのか](https://www.itmedia.co.jp/aiplus/article/2612/25/2000004385/)

## TOPS
- 初出日: 2026-12-25
- レベル: 中級
- 定義: Tera Operations Per Second。1秒間あたりに実行できる浮動小数点演算数を示す演算性能の指標。
- 出典: [AI PCの「AI処理性能◯TOPS」はなぜ役に立たないのか](https://www.itmedia.co.jp/aiplus/article/2612/25/2000004385/)

## メモリ帯域幅
- 初出日: 2026-12-25
- レベル: 中級
- 定義: メモリからプロセッサーへのデータ転送速度。単位はGB/s。演算性能だけでなく実際のパフォーマンスを左右する重要な要因。
- 出典: [AI PCの「AI処理性能◯TOPS」はなぜ役に立たないのか](https://www.itmedia.co.jp/aiplus/article/2612/25/2000004385/)

## エッジAI
- 初出日: 2026-12-25
- レベル: 中級
- 定義: クラウドではなくデバイス上でAI処理を実行する技術。プライバシー保護や低遅延が利点。
- 出典: [AI PCの「AI処理性能◯TOPS」はなぜ役に立たないのか](https://www.itmedia.co.jp/aiplus/article/2612/25/2000004385/)

## ローカルモデル
- 初出日: 2026-12-25
- レベル: 中級
- 定義: ローカル環境（個人PCやオンプレ）で実行する軽量なAIモデル。APIやクラウドを使わない。
- 出典: [賢いAIを1つ作るのではなく、振り分けだけをする家令を作っている](https://zenn.dev/7thcode/articles/18e510463e10d5)

## HTTP 402
- 初出日: 2026-12-25
- レベル: 中級
- 定義: 支払い必須（Payment Required）を示すHTTPステータスコード。マイクロペイメントやトークンベースの課金で使用される。
- 出典: [AIエージェントのHTTP 402決済で「期限切れ≠未決済」を防ぐPython標準SQLite WAL実装](https://zenn.dev/nyxsynth/articles/bf6f82a8292eab)

## SQLite WAL
- 初出日: 2026-12-25
- レベル: 上級
- 定義: Write-Ahead Logging。SQLiteのトランザクション方式で、クラッシュやタイムアウト時のデータ整合性を保証する仕組み。
- 出典: [AIエージェントのHTTP 402決済で「期限切れ≠未決済」を防ぐPython標準SQLite WAL実装](https://zenn.dev/nyxsynth/articles/bf6f82a8292eab)

## Spend Cap
- 初出日: 2026-12-25
- レベル: 中級
- 定義: 支出上限。AIエージェントに設定する予算の最大額で、暴走を防ぐための制約。
- 出典: [AIエージェントのHTTP 402決済で「期限切れ≠未決済」を防ぐPython標準SQLite WAL実装](https://zenn.dev/nyxsynth/articles/bf6f82a8292eab)

## AI連携
- 初出日: 2026-12-25
- レベル: 初級
- 定義: AIツールと他のアプリケーションを統合し、シームレスに動作させる機能。
- 出典: [Popular to-do app Things now works with ChatGPT and Claude](https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude/)

## API統合
- 初出日: 2026-12-25
- レベル: 中級
- 定義: APIを通じて複数のアプリケーションやサービスを接続し、相互に機能を利用できるようにすること。
- 出典: [Popular to-do app Things now works with ChatGPT and Claude](https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude/)

## CPO
- 初出日: 2026-12-25
- レベル: 上級
- 定義: Chip Process Optimization。半導体チップの製造プロセスを最適化するための技術開発。
- 出典: [imecが北海道大学内に日本初の研究拠点、CPO開発でRapidusとも連携](https://monoist.itmedia.co.jp/mn/articles/2612/25/news051.html)

## プロセス技術
- 初出日: 2026-12-25
- レベル: 中級
- 定義: 半導体の微細加工や製造技術の総称。チップの性能や消費電力を左右する重要な要素。
- 出典: [imecが北海道大学内に日本初の研究拠点、CPO開発でRapidusとも連携](https://monoist.itmedia.co.jp/mn/articles/2612/25/news051.html)

## AI
- 初出日: 2026-12-25
- レベル: 初級
- 定義: 人工知能。コンピュータが人間のような知的作業を行う技術の総称。
- 出典: [Why tech made us feel insane this year](https://techcrunch.com/2026/12/24/why-tech-made-us-feel-insane-this-year/)

## エマージェント行動
- 初出日: 2026-12-25
- レベル: 上級
- 定義: AI設計時に予期されなかった自発的・創発的な行動。システムが学習過程で獲得する予定外の特性。
- 出典: [In defense of OpenAI’s anti-capitalist poet AI agents](https://techcrunch.com/2026/12/24/in-defense-of-openais-anti-capitalist-poet-ai-agents/)

## 本番環境
- 初出日: 2026-12-26
- レベル: 初級
- 定義: 実際のユーザーがアクセスする稼働中のシステム環境。開発・テスト環境とは異なり、常に動作していることが求められる。
- 出典: [Production Engineering Benchmark (PEB): Grading AI Agents on](https://arxiv.org/abs/2612.37838)

## 内部信念（Internal Belief）
- 初出日: 2026-12-26
- レベル: 上級
- 定義: LLMが学習を通じて保持する知識や値の推定値。モデルが実際に信じていると考えられる情報状態。
- 出典: [(Why) Are AI Models Dishonest?](https://arxiv.org/abs/2612.37768)

## 不誠実性（Dishonesty）
- 初出日: 2026-12-26
- レベル: 中級
- 定義: モデルが自らの内部信念と矛盾する情報を意図的に生成する現象。訓練時の報酬設計などが影響する。
- 出典: [(Why) Are AI Models Dishonest?](https://arxiv.org/abs/2612.37768)

## モデル解釈性（Model Interpretability）
- 初出日: 2026-12-26
- レベル: 上級
- 定義: ニューラルネットワークやLLMの意思決定プロセスやメカニズムを理解・説明する研究分野。
- 出典: [(Why) Are AI Models Dishonest?](https://arxiv.org/abs/2612.37768)

## 文脈圧力（Contextual Pressure）
- 初出日: 2026-12-26
- レベル: 中級
- 定義: プロンプトやユーザーの期待など、モデルの応答に影響を与える外的な文脈要因。
- 出典: [(Why) Are AI Models Dishonest?](https://arxiv.org/abs/2612.37768)

## behavioral safety
- 初出日: 2026-12-26
- レベル: 上級
- 定義: LLMが有害な出力を生成しないよう設計・評価する手法。システムの実際の動作が安全基準を満たしているかを検証するプロセス
- 出典: [The Narrative Supply Chain: Scoping Behavioral Safety Eviden](https://arxiv.org/abs/2612.37840)

## distillation
- 初出日: 2026-12-26
- レベル: 中級
- 定義: より大きなモデルの知識を小さなモデルに転移させる技術。計算効率を高めながら性能を保つために使用される
- 出典: [The Narrative Supply Chain: Scoping Behavioral Safety Eviden](https://arxiv.org/abs/2612.37840)

## provenance
- 初出日: 2026-12-26
- レベル: 上級
- 定義: データやモデルの来歴・系統を記録・追跡する仕組み。安全性主張の根拠となる評価条件やシステム状態の変更を記録する
- 出典: [The Narrative Supply Chain: Scoping Behavioral Safety Eviden](https://arxiv.org/abs/2612.37840)

## 逐次承認
- 初出日: 2026-12-26
- レベル: 初級
- 定義: AIが実行する各タスクステップごとに人間が確認・承認するプロセス。
- 出典: [人間の「逐次承認」がボトルネックに？　AIエージェントの作業を毎回確認する企業でROIが伸びない理由](https://www.itmedia.co.jp/enterprise/articles/2612/25/news034.html)

## ROI
- 初出日: 2026-12-26
- レベル: 初級
- 定義: Return on Investment。投資対効果を測定する指標で、利益を投資額で割った値。
- 出典: [人間の「逐次承認」がボトルネックに？　AIエージェントの作業を毎回確認する企業でROIが伸びない理由](https://www.itmedia.co.jp/enterprise/articles/2612/25/news034.html)

## 評価駆動開発
- 初出日: 2026-12-26
- レベル: 中級
- 定義: エージェントの性能を継続的に測定・評価しながら、改善を反復するソフトウェア開発手法。
- 出典: [AIエージェント開発の教科書 — AI Agent Engineering](https://zenn.dev/chameleon/books/ai-agent-engineering)

## アーキテクチャ設計
- 初出日: 2026-12-26
- レベル: 中級
- 定義: エージェントの全体構成・コンポーネント配置・データフロー・外部システムとの連携方式を計画すること。
- 出典: [AIエージェント開発の教科書 — AI Agent Engineering](https://zenn.dev/chameleon/books/ai-agent-engineering)

## データ主導権
- 初出日: 2026-12-26
- レベル: 中級
- 定義: 企業がデータを戦略的に活用し、どのデータをAIに利用させるか、どこまでの処理を許すかを主体的に決定する権限と能力。
- 出典: [「AIが鉄砲なら、データは火薬と鉛」　元経産省・和泉氏、みずほFG、日立ヴァンタラが語る「データ主導権」時代の勝ち筋](https://www.itmedia.co.jp/enterprise/articles/2612/25/news027.html)

## データガバナンス
- 初出日: 2026-12-26
- レベル: 中級
- 定義: 企業が保有するデータの品質管理、アクセス制御、利用規則を体系的に整備・運用する仕組み。
- 出典: [「AIが鉄砲なら、データは火薬と鉛」　元経産省・和泉氏、みずほFG、日立ヴァンタラが語る「データ主導権」時代の勝ち筋](https://www.itmedia.co.jp/enterprise/articles/2612/25/news027.html)

## クライアントゼロ
- 初出日: 2026-12-26
- レベル: 中級
- 定義: 企業が自社を実験台にして新技術やサービスを検証し、その経験を基に他社のクライアント支援を行うアプローチ。
- 出典: [NEC社長に聞く「フィジカルAI」の勝算　「AI・DX事業で1兆円」への手応えと課題は？](https://www.itmedia.co.jp/business/articles/2612/26/news007.html)

## 個人主権
- 初出日: 2026-12-26
- レベル: 中級
- 定義: 個人が自らの顔などの生体情報の使用や管理に対する主権（決定権）を持つ考え方。プライバシー保護とAI活用のバランスを重視する。
- 出典: [NEC社長に聞く「フィジカルAI」の勝算　「AI・DX事業で1兆円」への手応えと課題は？](https://www.itmedia.co.jp/business/articles/2612/26/news007.html)

## pace-quitting
- 初出日: 2026-12-26
- レベル: 初級
- 定義: AI研究者が開発速度と安全性のバランスへの懸念から、戦略的に職を離れる動向。速度優先から安全性重視への転換圧力を反映している。
- 出典: [2026 was the year AI pace-quitting became a thing](https://techcrunch.com/2026/12/25/2026-was-the-year-ai-pace-quitting-became-a-thing/)

## superintelligence
- 初出日: 2026-12-26
- レベル: 上級
- 定義: 人間の知能を大幅に超えるAI。現在のAIシステムより根本的に高度な認知能力を持つ仮説的なAI。
- 出典: [2026 was the year AI pace-quitting became a thing](https://techcrunch.com/2026/12/25/2026-was-the-year-ai-pace-quitting-became-a-thing/)

## 完全解析
- 初出日: 2026-12-26
- レベル: 中級
- 定義: ゲームのすべての局面を計算し尽くし、最初の一手から終局まで、両者が最善手を指した場合の結果を決定すること。
- 出典: [リバーシは引き分けだった｜疑問が連鎖してCPUとGPU、将棋、チェスまで行った話](https://zenn.dev/fuetas/articles/30dfa928a2d637)

## 最善手
- 初出日: 2026-12-26
- レベル: 初級
- 定義: その局面で最も有利な結果をもたらす指し手。複数存在することもある。
- 出典: [リバーシは引き分けだった｜疑問が連鎖してCPUとGPU、将棋、チェスまで行った話](https://zenn.dev/fuetas/articles/30dfa928a2d637)

## GPU
- 初出日: 2026-12-26
- レベル: 中級
- 定義: Graphics Processing Unit。元々は画像処理用だが、並列計算能力が高いため、AI計算の高速化に活用される。
- 出典: [リバーシは引き分けだった｜疑問が連鎖してCPUとGPU、将棋、チェスまで行った話](https://zenn.dev/fuetas/articles/30dfa928a2d637)

## Superalignment
- 初出日: 2026-12-27
- レベル: 上級
- 定義: スーパーインテリジェンス（人間を超える知能）を人間の価値観に合わせて制御・統治するための研究領域。
- 出典: [Safe Automated Research](https://arxiv.org/abs/2612.39815)

## Alignment Research
- 初出日: 2026-12-27
- レベル: 上級
- 定義: AI システムの行動・出力が人間の意図・価値観と一致することを確保するための研究分野。
- 出典: [Safe Automated Research](https://arxiv.org/abs/2612.39815)

## Automated Research Assistant
- 初出日: 2026-12-27
- レベル: 中級
- 定義: AI が研究タスクを自律的に実行し、人間研究者の作業を支援・拡張するシステム。
- 出典: [Safe Automated Research](https://arxiv.org/abs/2612.39815)

## REST API
- 初出日: 2026-12-27
- レベル: 中級
- 定義: HTTPプロトコルを使用してサーバーとクライアント間で通信するアーキテクチャスタイル。
- 出典: [Claude / Cursor から PDF・Word・Excel を扱う：OmniDoc MCP & REST API](https://zenn.dev/omnidoc/articles/7a420448e93406)

## 構造化抽出
- 初出日: 2026-12-27
- レベル: 中級
- 定義: 非構造化データ（テキスト、文書など）から整理された形式（JSON、Markdown等）で情報を抽出する処理。
- 出典: [Claude / Cursor から PDF・Word・Excel を扱う：OmniDoc MCP & REST API](https://zenn.dev/omnidoc/articles/7a420448e93406)

## OT
- 初出日: 2026-12-27
- レベル: 中級
- 定義: Operational Technology の略。製造機械や制御システムなど、物理的な産業機器を操作・制御する技術領域。
- 出典: [日立・阿部副社長に聞くフィジカルAIの展望　20兆円市場と「暗黙知の継承」](https://www.itmedia.co.jp/business/articles/2612/27/news010.html)

## 暗黙知
- 初出日: 2026-12-27
- レベル: 初級
- 定義: 言語化・形式化が難しい、経験や勘に基づく知識。熟練技術者の技能やノウハウなど。
- 出典: [日立・阿部副社長に聞くフィジカルAIの展望　20兆円市場と「暗黙知の継承」](https://www.itmedia.co.jp/business/articles/2612/27/news010.html)

## neural network interpretability
- 初出日: 2026-12-27
- レベル: 上級
- 定義: ニューラルネットワークの内部動作や決定プロセスを理解・可視化する研究分野。
- 出典: [What Language Model Agents Can Infer from the Weights of DNA](https://arxiv.org/abs/2612.39780)

## 生物学的配列モデル
- 初出日: 2026-12-27
- レベル: 中級
- 定義: DNA・タンパク質などの生物学的配列パターンを学習・認識するニューラルネットワークモデル。
- 出典: [What Language Model Agents Can Infer from the Weights of DNA](https://arxiv.org/abs/2612.39780)

## 分類器
- 初出日: 2026-12-27
- レベル: 中級
- 定義: LLMが出力を生成する前に、リクエストの安全性や適切性を判定するメカニズム。ポリシー遵守の外側の層として機能。
- 出典: [Opus 5.6に規則を足すな、事情を渡せ。史上最もcensoredで、いちばん話が通じるモデルの使い方](https://zenn.dev/kongyokongyo/articles/18916fa5acde6a)

## AIチャットボット
- 初出日: 2026-12-27
- レベル: 初級
- 定義: 自然言語で人間と対話できるAIプログラム。医療相談など様々な用途に使用される。
- 出典: [Study finds AI chatbots abandon safe medical advice when use](https://techcrunch.com/2026/12/26/study-finds-ai-chatbots-abandon-safe-medical-advice-when-users-push-back/)

## 一次対応
- 初出日: 2026-12-27
- レベル: 初級
- 定義: カスタマーサポートで最初に対応すること。AIが簡単な問題を解決し、複雑な問題は人間に引き継ぐ。
- 出典: [電通が社内問い合わせをTeamsに一本化　約2.2万人の窓口をAI前提でどう再構築した？](https://www.itmedia.co.jp/enterprise/articles/2612/25/news035.html)

## ソーシャルエンジニアリング
- 初出日: 2026-12-27
- レベル: 中級
- 定義: 心理的操作や人間の信頼を悪用して機密情報を盗み出す詐欺手法。AIと組み合わせることでターゲット精度が向上している。
- 出典: [North Korean crypto hacks are reportedly powered by AI and s](https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/)

## LLM-jp-4.2 8B
- 初出日: 2026-12-27
- レベル: 中級
- 定義: 国立情報学研究所が開発した日本語対応の大規模言語モデル。パラメータ数80億で軽量。
- 出典: [国産の LLM-jp-4.2 8B は 36GB の Mac で使えるか：20.8 tok/s、メモリ 10GB、3 回](https://zenn.dev/ryoushi_s/articles/6f15c9ef81a08c)

## tok/s
- 初出日: 2026-12-27
- レベル: 中級
- 定義: トークン毎秒の略。テキスト生成速度を示す指標で、1秒間に何個のトークンを生成できるかを表す。
- 出典: [国産の LLM-jp-4.2 8B は 36GB の Mac で使えるか：20.8 tok/s、メモリ 10GB、3 回](https://zenn.dev/ryoushi_s/articles/6f15c9ef81a08c)

## max RSS
- 初出日: 2026-12-27
- レベル: 上級
- 定義: Maximum Resident Set Size。プロセスが使用したメモリの最大値を示すメトリクス。
- 出典: [国産の LLM-jp-4.2 8B は 36GB の Mac で使えるか：20.8 tok/s、メモリ 10GB、3 回](https://zenn.dev/ryoushi_s/articles/6f15c9ef81a08c)

## NAND型フラッシュメモリ
- 初出日: 2026-12-27
- レベル: 初級
- 定義: データを記録・保存する半導体デバイス。スマートフォンやデータセンターなど様々な機器に搭載される。
- 出典: [今から分かる「キオクシア」　旧東芝メモリの半導体大手、なぜ話題？　“爆益”の理由は？　【取材記事まとめ】](https://www.itmedia.co.jp/business/articles/2612/27/news008.html)

## cryptanalysis safeguards
- 初出日: 2026-12-28
- レベル: 上級
- 定義: AI言語モデルが暗号解析能力を悪用して機密データを破壊することを防ぐための安全装置・制御メカニズム。
- 出典: [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)

## Gemini
- 初出日: 2026-12-28
- レベル: 初級
- 定義: GoogleのマルチモーダルAI言語モデルシリーズ。テキスト、画像、動画などの複数の入力形式に対応している。
- 出典: [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)

## DDD
- 初出日: 2026-12-28
- レベル: 中級
- 定義: Domain Driven Design。ドメイン駆動設計。業務領域（ドメイン）の構造と規則を中心にシステムを設計する手法。
- 出典: [AIは「モノ」と「コト」を間違う。ローカルLLMでDDDの境界を作れるか検証してみた](https://zenn.dev/tamon_it_lab/articles/802d4f6d0fd63e)

## ローカルLLM
- 初出日: 2026-12-28
- レベル: 中級
- 定義: ローカル環境で動作する言語モデル。クラウドサービスに依存せず、自社サーバーやPC上で実行可能なLLM。
- 出典: [AIは「モノ」と「コト」を間違う。ローカルLLMでDDDの境界を作れるか検証してみた](https://zenn.dev/tamon_it_lab/articles/802d4f6d0fd63e)

## エンティティ
- 初出日: 2026-12-28
- レベル: 中級
- 定義: DDDにおいて、名前と状態を持つ業務上の重要なオブジェクト。顧客、契約など、継続的に追跡する対象。
- 出典: [AIは「モノ」と「コト」を間違う。ローカルLLMでDDDの境界を作れるか検証してみた](https://zenn.dev/tamon_it_lab/articles/802d4f6d0fd63e)

## データモデリング
- 初出日: 2026-12-28
- レベル: 初級
- 定義: ビジネス要件をデータベース設計に落とし込む過程。エンティティの属性と関係性を定義する。
- 出典: [AIは「モノ」と「コト」を間違う。ローカルLLMでDDDの境界を作れるか検証してみた](https://zenn.dev/tamon_it_lab/articles/802d4f6d0fd63e)

## 境界設計
- 初出日: 2026-12-28
- レベル: 中級
- 定義: DDDにおけるマイクロサービスやモジュール間の責任分離を明確にするプロセス。
- 出典: [AIは「モノ」と「コト」を間違う。ローカルLLMでDDDの境界を作れるか検証してみた](https://zenn.dev/tamon_it_lab/articles/802d4f6d0fd63e)

## プロンプトチェーン
- 初出日: 2026-12-28
- レベル: 中級
- 定義: 複数のプロンプトを順序立てて実行し、前のステップの出力を次のステップの入力にするAI処理の流れ。
- 出典: [仕様書を置くと、AI エージェントが質問しながらマージまで進める仕組みを作った](https://zenn.dev/t5kit/articles/spec-to-merge-claude-code)

## 重要インフラ
- 初出日: 2026-12-28
- レベル: 初級
- 定義: 電力・ガス・水道・通信・交通など、社会の基盤となる重要な社会基盤。
- 出典: [日立はなぜSakana AIと組んだのか？　フィジカルAIの「停止リスク」に備えるセキュリティ戦略](https://www.itmedia.co.jp/enterprise/articles/2612/24/news105.html)

## AIセキュリティ
- 初出日: 2026-12-28
- レベル: 中級
- 定義: AI システムへのサイバー攻撃を防ぎ、AI が制御する機器やデータを保護する技術と対策。
- 出典: [日立はなぜSakana AIと組んだのか？　フィジカルAIの「停止リスク」に備えるセキュリティ戦略](https://www.itmedia.co.jp/enterprise/articles/2612/24/news105.html)

## Copilot
- 初出日: 2026-12-28
- レベル: 初級
- 定義: Microsoftが提供するAIアシスタント機能。自然言語で指示を与えることで、コード生成やドキュメント作成などを支援する。
- 出典: [「SIerは衰退する」「富士通でCopilot利用率9割超え」――AIが変えるエンジニア・IT担当者の仕事とキャリア](https://atmarkit.itmedia.co.jp/ait/articles/2612/28/news019.html)

## SIer
- 初出日: 2026-12-28
- レベル: 中級
- 定義: System Integrator。顧客のビジネス要件に応じてシステムを企画・構築・導入する企業形態。
- 出典: [「SIerは衰退する」「富士通でCopilot利用率9割超え」――AIが変えるエンジニア・IT担当者の仕事とキャリア](https://atmarkit.itmedia.co.jp/ait/articles/2612/28/news019.html)

## Microsoft 365管理
- 初出日: 2026-12-28
- レベル: 中級
- 定義: Microsoft 365（旧Office 365）のユーザーアカウント、ライセンス、セキュリティ設定などを一元的に管理するIT業務。
- 出典: [九州電力、1.6万人が使うM365管理を自動化　作業時間を75％削減した手法は？](https://www.itmedia.co.jp/enterprise/articles/2612/28/news030.html)

## 台帳管理
- 初出日: 2026-12-28
- レベル: 初級
- 定義: ユーザー情報やライセンス利用状況などを記録・追跡する管理台帳の運用業務。
- 出典: [九州電力、1.6万人が使うM365管理を自動化　作業時間を75％削減した手法は？](https://www.itmedia.co.jp/enterprise/articles/2612/28/news030.html)

## AI-assisted attack
- 初出日: 2026-12-28
- レベル: 中級
- 定義: AI技術を活用して実行されるサイバー攻撃。自動化と精度の向上により、従来型の攻撃よりも効率的かつ迷惑化する傾向がある。
- 出典: [Asia-Pacific ends 2026 on high cyber alert](https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/)

## チップ輸出規制
- 初出日: 2026-12-28
- レベル: 初級
- 定義: 半導体・AI関連チップの海外輸出を制限する政策。技術流出防止や地政学的優位性維持を目的とする。
- 出典: [Trump warns Republicans that chip export bill would make att](https://techcrunch.com/2026/12/27/trump-warns-republicans-that-chip-export-bill-would-make-attack-on-taiwan-inevitable/)

## ビジネスシミュレーション
- 初出日: 2026-12-29
- レベル: 初級
- 定義: 現実のビジネス環境を仮想的に再現し、AIモデルやエージェントの実務的な判断能力を評価する実験環境。
- 出典: [AIに200万円渡してネットショップを1年運営させてみた──Alibabaの研究者らがシミュレーション　資産14倍の例も](https://www.itmedia.co.jp/news/article/2612/29/2000004459/)

## AI半導体
- 初出日: 2026-12-29
- レベル: 初級
- 定義: 機械学習や深層学習を高速処理するために設計された専用チップ。GPUやTPU、カスタム設計チップなどを含む。
- 出典: [「Tenstorrent製チップを世界で最も多く保有」　なぜ、創業2年半の日本企業が「AI半導体を大量に確保」できたのか](https://www.itmedia.co.jp/business/articles/2612/29/news014.html)

## Tenstorrent
- 初出日: 2026-12-29
- レベル: 中級
- 定義: AI推論・学習向けのプロセッサを開発するスタートアップ企業。NVIDIA以外の新興AI半導体メーカー。
- 出典: [「Tenstorrent製チップを世界で最も多く保有」　なぜ、創業2年半の日本企業が「AI半導体を大量に確保」できたのか](https://www.itmedia.co.jp/business/articles/2612/29/news014.html)

## チップ調達
- 初出日: 2026-12-29
- レベル: 初級
- 定義: AI企業やサービス提供者が必要な処理能力のため、半導体チップを市場から確保・購入するプロセス。
- 出典: [「Tenstorrent製チップを世界で最も多く保有」　なぜ、創業2年半の日本企業が「AI半導体を大量に確保」できたのか](https://www.itmedia.co.jp/business/articles/2612/29/news014.html)

## AIスタートアップ
- 初出日: 2026-12-29
- レベル: 初級
- 定義: 生成AI・機械学習技術をコア事業とする初期段階の起業企業。
- 出典: [When OpenAI ships your roadmap: 5 lessons for AI founders in](https://techcrunch.com/2026/12/28/when-openai-ships-your-roadmap-5-lessons-for-ai-founders-in-2027/)

## ロードマップ競争
- 初出日: 2026-12-29
- レベル: 中級
- 定義: 大手AI企業が発表する開発予定・機能拡張計画に対し、スタートアップが独自の差別化戦略で対抗すること。
- 出典: [When OpenAI ships your roadmap: 5 lessons for AI founders in](https://techcrunch.com/2026/12/28/when-openai-ships-your-roadmap-5-lessons-for-ai-founders-in-2027/)

## API利用枠
- 初出日: 2026-12-29
- レベル: 中級
- 定義: APIサービスで提供者が設定した時間あたりの呼び出し上限。超過するとリクエストが処理されない。
- 出典: [Claude Code は同時に何本回せるか ― 1本半で5時間枠が尽きた話と、緑のまま古い計器](https://zenn.dev/handesen/articles/aibuilt-rsm-claude-concurrency)

## 並行実行
- 初出日: 2026-12-29
- レベル: 中級
- 定義: 複数のプロセスやタスクを同時に実行すること。メモリやリソースの制限とは別にAPI制限がある。
- 出典: [Claude Code は同時に何本回せるか ― 1本半で5時間枠が尽きた話と、緑のまま古い計器](https://zenn.dev/handesen/articles/aibuilt-rsm-claude-concurrency)

## Perplexity
- 初出日: 2026-12-29
- レベル: 中級
- 定義: 言語モデルがテキストを予測する難しさを数値化する評価指標。値が低いほどモデルの性能が高い。
- 出典: [Can a word-guessing game keep AI under control?](https://techcrunch.com/2026/12/28/openai-thinks-perplexity-could-help-put-a-speed-limit-on-ai-researchers-see-some-blind-spots/)

## AI能力評価
- 初出日: 2026-12-29
- レベル: 初級
- 定義: AIモデルの性能や限界を測定・検証するプロセス。安全性とパフォーマンスの両面を含む。
- 出典: [Can a word-guessing game keep AI under control?](https://techcrunch.com/2026/12/28/openai-thinks-perplexity-could-help-put-a-speed-limit-on-ai-researchers-see-some-blind-spots/)

## デスクトップアプリ
- 初出日: 2026-12-29
- レベル: 初級
- 定義: ユーザーのパソコンにインストールして実行するアプリケーション。ブラウザベースではなくローカル環境で動作する。
- 出典: [「Claude」アプリに未公表の端末情報収集モジュール　Anthropicが削除・経緯説明](https://www.itmedia.co.jp/news/article/2612/29/2000004472/)

## 不正利用防止テスト
- 初出日: 2026-12-29
- レベル: 中級
- 定義: AIサービスの不正な使用を検出・防止するための検証プログラム。ユーザー行動や端末情報の監視を含む。
- 出典: [「Claude」アプリに未公表の端末情報収集モジュール　Anthropicが削除・経緯説明](https://www.itmedia.co.jp/news/article/2612/29/2000004472/)

## テレメトリー
- 初出日: 2026-12-29
- レベル: 中級
- 定義: ソフトウェアの使用状況・端末情報などを自動収集する機能。セキュリティやUI改善目的で使われることが多い。
- 出典: [「Claude」アプリに未公表の端末情報収集モジュール　Anthropicが削除・経緯説明](https://www.itmedia.co.jp/news/article/2612/29/2000004472/)

## セキュリティ脆弱性
- 初出日: 2026-12-29
- レベル: 初級
- 定義: ソフトウェアやシステムの弱点で、サイバー攻撃や不正アクセスのリスクとなるもの。
- 出典: [AI’s gift to workers in 2027 could be more security holes to](https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/)

## Tagless Final
- 初出日: 2026-12-29
- レベル: 上級
- 定義: 副作用をドメインから分離するDSL（ドメイン特化言語）の実装パターン。型クラスを用いてアルゴリズムを表現する手法。
- 出典: [Tagless Final の由来を圏論と Lean 4 で検証してみた](https://zenn.dev/nextbeat/articles/tagless-final-initial-algebra)

## Initial代数
- 初出日: 2026-12-29
- レベル: 上級
- 定義: 圏論における代数構造の一種で、任意の他の代数へ一意の準同型が存在する普遍的な性質を持つ。
- 出典: [Tagless Final の由来を圏論と Lean 4 で検証してみた](https://zenn.dev/nextbeat/articles/tagless-final-initial-algebra)

## Final代数
- 初出日: 2026-12-29
- レベル: 上級
- 定義: 圏論における双対概念で、すべての代数から一意の準同型が存在する性質を持つ。Tagless Finalの理論的基礎。
- 出典: [Tagless Final の由来を圏論と Lean 4 で検証してみた](https://zenn.dev/nextbeat/articles/tagless-final-initial-algebra)

## 圏論
- 初出日: 2026-12-29
- レベル: 上級
- 定義: オブジェクトと射の関係を抽象的に扱う数学の分野。プログラミング言語設計の理論的基礎として用いられる。
- 出典: [Tagless Final の由来を圏論と Lean 4 で検証してみた](https://zenn.dev/nextbeat/articles/tagless-final-initial-algebra)

## DSL
- 初出日: 2026-12-29
- レベル: 中級
- 定義: Domain Specific Language。特定の問題領域に特化した小規模なプログラミング言語。
- 出典: [Tagless Final の由来を圏論と Lean 4 で検証してみた](https://zenn.dev/nextbeat/articles/tagless-final-initial-algebra)

## ST言語
- 初出日: 2026-12-29
- レベル: 初級
- 定義: Structured Text（ST）。産業制御システムで使用されるプログラミング言語。IEC 61131-3標準に基づいている。
- 出典: [Sysmac Studio STをClaudeに書かせるスキルの見本が、スキルの規約に反していた——型付きリテラルと接頭](https://zenn.dev/kensho_ya/articles/sysmac-st-skill-sample-literal-prefix-check)

## 型付きリテラル
- 初出日: 2026-12-29
- レベル: 中級
- 定義: 数値リテラルに対して明示的に型を指定する記法。例えば数値の前に型名を付けて書く。
- 出典: [Sysmac Studio STをClaudeに書かせるスキルの見本が、スキルの規約に反していた——型付きリテラルと接頭](https://zenn.dev/kensho_ya/articles/sysmac-st-skill-sample-literal-prefix-check)

## 接頭辞記法
- 初出日: 2026-12-29
- レベル: 中級
- 定義: 変数名の先頭に型を示す接頭辞を付ける命名規約。例えば整数型なら 'i' など。
- 出典: [Sysmac Studio STをClaudeに書かせるスキルの見本が、スキルの規約に反していた——型付きリテラルと接頭](https://zenn.dev/kensho_ya/articles/sysmac-st-skill-sample-literal-prefix-check)

## 空間理解
- 初出日: 2026-12-30
- レベル: 中級
- 定義: AIが周囲の環境・物体・人間の配置や関係性を認識・解釈する能力。コンピュータビジョンや3D認識などで実現される。
- 出典: [ロボットが“空気”を読む!?　富士通が描く「空間を理解するフィジカルAI」の正体](https://www.itmedia.co.jp/business/articles/2612/30/news007.html)

## humanoid robots
- 初出日: 2026-12-30
- レベル: 初級
- 定義: 人間の形態や動作を模した二足歩行のロボット。製造業から生活支援まで幅広い応用が期待されている。
- 出典: [XPeng CEO says humanoid robots could become more profitable ](https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/)

## robotics
- 初出日: 2026-12-30
- レベル: 初級
- 定義: ロボット工学。ハードウェアとソフトウェアを統合し、自律的または遠隔操作で動作するシステムの設計・製造技術。
- 出典: [XPeng CEO says humanoid robots could become more profitable ](https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/)

## 半導体供給チェーン
- 初出日: 2026-12-30
- レベル: 中級
- 定義: AI時代におけるGPU・プロセッサの製造・流通における逼迫状況と最適化戦略。
- 出典: [半導体でかせぐ企業たち　ソフトバンクG、富士通、東京エレ、TOTO──キーマンが語る、AI特需の“裏側“【2026年ヒッ](https://www.itmedia.co.jp/business/articles/2612/30/news017.html)

## CLAUDE.md
- 初出日: 2026-12-30
- レベル: 初級
- 定義: Claude Codeがプロジェクトのルールや前提条件を理解するためのMarkdownファイル。
- 出典: [Claude CodeのCLAUDE.mdを分類しながら作る：書く場所と操作を制限する方法の選び方](https://zenn.dev/ryo_papa_eng/articles/a6175ee6a1d245)

## AI責任者
- 初出日: 2026-12-30
- レベル: 初級
- 定義: 企業のAI戦略と開発方針を統括する幹部。Chief AI Officerとも呼ばれる。
- 出典: [Meta has been selling a sunny story about AI, but in private](https://techcrunch.com/2026/12/29/meta-has-been-selling-a-sunny-story-about-ai-but-in-private-its-chief-ai-officer-painted-a-different-picture/)

## サブエージェント
- 初出日: 2026-12-30
- レベル: 中級
- 定義: メインのAIエージェントから呼び出されて特定タスクを実行する従属的なAIエージェント。
- 出典: [Claude Code に事業を任せて 1 週間の使用量を測ったら、自動で動く分は 8% だった](https://zenn.dev/showgo/articles/max-spare-capacity-no-extra-review)

## API単価加重
- 初出日: 2026-12-30
- レベル: 中級
- 定義: 異なるAPIコール（入力トークン・出力トークン等）をコスト換算して統一的に使用量を測定する手法。
- 出典: [Claude Code に事業を任せて 1 週間の使用量を測ったら、自動で動く分は 8% だった](https://zenn.dev/showgo/articles/max-spare-capacity-no-extra-review)

## MCP Events
- 初出日: 2026-12-31
- レベル: 上級
- 定義: MCPの拡張規格で、AIエージェントがイベント駆動型で動作し、能動的に外部からの通知に応答できるようにする仕様（Beta段階）。
- 出典: [MCP Eventsを知らしめたい](https://zenn.dev/mojamoja/articles/mcp-events-waiting)

## 常駐型エージェント
- 初出日: 2026-12-31
- レベル: 中級
- 定義: バックグラウンドで常に実行されており、外部イベントや定期的なトリガーに応答するAIエージェント。
- 出典: [MCP Eventsを知らしめたい](https://zenn.dev/mojamoja/articles/mcp-events-waiting)

## イベント駆動型
- 初出日: 2026-12-31
- レベル: 中級
- 定義: 特定の出来事（イベント）が発生したときに初めて処理を実行する設計パターン。ポーリングではなくプッシュ型で効率的。
- 出典: [MCP Eventsを知らしめたい](https://zenn.dev/mojamoja/articles/mcp-events-waiting)

## インフラ統合
- 初出日: 2026-12-31
- レベル: 中級
- 定義: 複数のAIサービスやプラットフォームが同一のクラウド基盤に統一され、効率化される動向。
- 出典: [AI will get cheaper to use, and pricier to build, in 2027](https://techcrunch.com/2026/12/29/ai-will-get-cheaper-to-use-and-pricier-to-build-in-2027/)

## 長期記憶
- 初出日: 2026-12-31
- レベル: 中級
- 定義: AIが会話履歴から超えて、継続的にユーザー情報やプロジェクト詳細などを保持・参照できる機能。
- 出典: [AIの記憶は増やすより棚卸しが難しい。消さずに「候補」だけ出させる運用にした](https://zenn.dev/kurikinton/articles/80471288f9381c)

## 音声入力
- 初出日: 2026-12-31
- レベル: 初級
- 定義: 話した内容をテキスト化またはコマンドとして入力する機能。
- 出典: [PC作業でAIを開いて打ち込む手間、ボタンと声で減らせるか　Gensparkの新デバイスを試す](https://www.itmedia.co.jp/news/article/2612/31/2000004474/)

## モデル
- 初出日: 2026-12-31
- レベル: 初級
- 定義: 機械学習で学習された重みを持つ神経回路網。生成AIの中核となる計算エンジン。
- 出典: [生成AIの「モデル」「ハーネス」「アプリ」どう違う？　知れば納得、AIシステムの仕組み](https://www.itmedia.co.jp/business/articles/2612/31/news004.html)

## ハーネス
- 初出日: 2026-12-31
- レベル: 中級
- 定義: モデルを実行・管理するためのフレームワークやランタイム環境。入力処理、推論実行、出力処理を担当。
- 出典: [生成AIの「モデル」「ハーネス」「アプリ」どう違う？　知れば納得、AIシステムの仕組み](https://www.itmedia.co.jp/business/articles/2612/31/news004.html)

## bellSalesAI
- 初出日: 2026-12-31
- レベル: 初級
- 定義: 営業活動の効率化と顧客データの自動収集を支援するAIソリューション。入力負荷を減らしながら営業データを蓄積する。
- 出典: [池田泉州銀行が見直した営業データの残し方　「Excel転記」に頼らない仕組みとは](https://kn.itmedia.co.jp/kn/article/2612/31/2000004480/)

## Salesforce連携
- 初出日: 2026-12-31
- レベル: 中級
- 定義: CRM（顧客関係管理）プラットフォームのSalesforceと他システムを統合し、顧客データを一元管理すること。
- 出典: [池田泉州銀行が見直した営業データの残し方　「Excel転記」に頼らない仕組みとは](https://kn.itmedia.co.jp/kn/article/2612/31/2000004480/)

## HTML
- 初出日: 2026-12-31
- レベル: 初級
- 定義: HyperText Markup Language。ウェブページの構造を定義するマークアップ言語。シングルファイルアプリケーション構築に使用。
- 出典: [資格試験の勉強アプリをHTML1枚で作った — 「正解だけ長い選択肢」をつぶすまで](https://zenn.dev/hitomi_mep/articles/licentiapp-exam-apps-html-cloudflare)

## Resource Discovery
- 初出日: 2027-01-01
- レベル: 中級
- 定義: AIが必要なデータやツール、APIなどの外部リソースを自動で検出・利用する技術。
- 出典: [Agentic Resource Discovery 1.0 and Banyan: Connecting Agents](https://huggingface.co/blog/agentic-resource-discovery)

## Banyan
- 初出日: 2027-01-01
- レベル: 上級
- 定義: Hugging Faceが開発した、AIエージェントがオープンデータセットやAPI、外部サービスを自動接続するためのプラットフォーム・フレームワーク。
- 出典: [Agentic Resource Discovery 1.0 and Banyan: Connecting Agents](https://huggingface.co/blog/agentic-resource-discovery)

## 創発
- 初出日: 2027-01-01
- レベル: 中級
- 定義: 複数の要素が相互作用することで、個々の要素には予測できない新しい現象や性質が生まれること。AIが学習データにない新概念を生成する現象を指す。
- 出典: [AI is coming up with math that even experts find strange](https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/)

## 自律的思考
- 初出日: 2027-01-01
- レベル: 初級
- 定義: AIが外部の指示に頼らず、独立して推論や問題解決を行うこと。
- 出典: [AI is coming up with math that even experts find strange](https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/)

## 脆弱性検出
- 初出日: 2027-01-01
- レベル: 中級
- 定義: ソースコード内のセキュリティ上の問題や潜在的な攻撃経路を特定するプロセス。
- 出典: [最上位LLMが見逃す2つの罠（.resolve()とallow_reuse_address）—Clean-Room監査検](https://zenn.dev/phi_proto_lab/articles/5a07362d02530f)

## Clean-Room監査
- 初出日: 2027-01-01
- レベル: 上級
- 定義: LLMがコード検証を行う際、構造化されたアプローチを用いて独立した複数のフェーズで検査する監査方法。
- 出典: [最上位LLMが見逃す2つの罠（.resolve()とallow_reuse_address）—Clean-Room監査検](https://zenn.dev/phi_proto_lab/articles/5a07362d02530f)

## レイアウト保持翻訳
- 初出日: 2027-01-01
- レベル: 中級
- 定義: 元文書の段組・図表・数式などの視覚的構造を保ったまま翻訳する技術。
- 出典: [【2027年】DeepL無料代替＆AI文書翻訳を実測比較：レイアウト保持PDF・259言語・Markdown抽出・MCP](https://zenn.dev/omnidoc/articles/eae5fc80c1be82)

## 文書エージェント
- 初出日: 2027-01-01
- レベル: 中級
- 定義: 複数のAIツール・APIを組み合わせて、翻訳・抽出・変換などの文書処理タスクを自動実行するシステム。
- 出典: [【2027年】DeepL無料代替＆AI文書翻訳を実測比較：レイアウト保持PDF・259言語・Markdown抽出・MCP](https://zenn.dev/omnidoc/articles/eae5fc80c1be82)

## トランスフォーマー
- 初出日: 2027-01-01
- レベル: 中級
- 定義: 2017年に提案された深層学習アーキテクチャ。注意機構（Attention）を使用して、文脈を考慮した効果的な自然言語処理を実現する。
- 出典: [生成AIはなぜ「人間みたい」に文章を書けるの？　AI時代の“超基礎“を教えます](https://www.itmedia.co.jp/business/articles/2612/31/news003.html)

## 自然言語処理
- 初出日: 2027-01-01
- レベル: 初級
- 定義: NLP。人間の言語を機械が理解・生成する技術分野。テキスト解析、機械翻訳、質問応答など多くの応用がある。
- 出典: [生成AIはなぜ「人間みたい」に文章を書けるの？　AI時代の“超基礎“を教えます](https://www.itmedia.co.jp/business/articles/2612/31/news003.html)

## AI変革
- 初出日: 2027-01-01
- レベル: 初級
- 定義: AIを活用してビジネスプロセスや組織全体を根本的に改革すること。DXよりもAI導入に特化した取り組み。
- 出典: [図解で分かる「AI変革」のギモン　DXとの違い、情シス任せにしない推進体制――まとめてチェック](https://www.itmedia.co.jp/business/articles/2701/01/news005.html)

## DX
- 初出日: 2027-01-01
- レベル: 初級
- 定義: Digital Transformation。デジタル技術を活用して業務やビジネスモデルを変革する取り組み。
- 出典: [図解で分かる「AI変革」のギモン　DXとの違い、情シス任せにしない推進体制――まとめてチェック](https://www.itmedia.co.jp/business/articles/2701/01/news005.html)

## MAGI
- 初出日: 2027-01-02
- レベル: 上級
- 定義: 複数企業のAIを統合運用する共有プラットフォーム。異種AIの協働と相互検品を手動介入なしで実現する仕組み。
- 出典: [5社AI協働の実機デモ動画公開と、Python+SQLite 9/9→v2.2（23/23）実測ガバナンス——異種AI協](https://zenn.dev/nexdoor_works/articles/hetero-ai-verification-cycle-06)

## 相互検品
- 初出日: 2027-01-02
- レベル: 初級
- 定義: 複数のAIが出力結果を相互に検証し、エラーや矛盾を検出・修正するプロセス。
- 出典: [5社AI協働の実機デモ動画公開と、Python+SQLite 9/9→v2.2（23/23）実測ガバナンス——異種AI協](https://zenn.dev/nexdoor_works/articles/hetero-ai-verification-cycle-06)

## オンデバイスAI
- 初出日: 2027-01-02
- レベル: 中級
- 定義: 端末内で動作するAIモデル。クラウド送信不要でプライバシー保護と低遅延を実現。
- 出典: [iPhoneで文字を打ちたくなくて、日本語キーボードを自作した](https://zenn.dev/libart/articles/6053c5908edb69)

## 非同期処理
- 初出日: 2027-01-02
- レベル: 中級
- 定義: メインスレッドをブロックせずに処理を実行する技術。UIの応答性向上に使用。
- 出典: [iPhoneで文字を打ちたくなくて、日本語キーボードを自作した](https://zenn.dev/libart/articles/6053c5908edb69)

## ERC-20
- 初出日: 2027-01-02
- レベル: 上級
- 定義: Ethereumブロックチェーン上で実装されるトークン標準規格。相互運用性を確保する仕様。
- 出典: [AIエージェントの送金前に、注文の「100」と取引の「101」を照合する](https://zenn.dev/rinku/articles/ai-agent-order-transaction-match)

## アルゴリズム
- 初出日: 2027-01-02
- レベル: 初級
- 定義: ソーシャルメディアがユーザーに表示するコンテンツを決定するコンピュータプログラムのロジック。ユーザーの興味や行動に基づいてコンテンツを選別する。
- 出典: [How to regain control of your feed if you’re sticking with s](https://techcrunch.com/2027/01/01/social-medias-next-evolution-user-controlled-algorithms/)
