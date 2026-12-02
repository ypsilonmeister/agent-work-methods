# agent-work-methods · エージェントの仕事の方法集

AIエージェントに仕事をさせる中で、実際に失敗して学んだ「仕事の進め方」のスキル集です。各スキルは `SKILL.md` 形式で、対応するエージェントの skills ディレクトリにフォルダごと置いて使えます。

A collection of working methods for AI agents, each learned from a real failure in day-to-day operation: how to decompose and verify hard tasks, how to build against undocumented APIs, how to detect failures that look like success, and how to verify work delegated to other agents.

## 使い方

1. 下の一覧から作業に合うスキルの `SKILL.md` を開きます。
2. エージェントがスキルの読み込みに対応していれば、環境の手順に従って対象フォルダを配置します。読み込み機能がなければ、`SKILL.md` を作業の指示として渡します。
3. 本文の手順を、エージェントが利用できるツールと作業対象の資料で進めます。連携が必要なときは、環境のツール一覧や公式ドキュメントを確認します。

Muse でのツール検索や連携設定は、任意の [Muse 向けガイド](docs/muse.md) を参照してください。

## 収録スキル

| スキル | 内容 |
|---|---|
| [hard_task_playbook](hard_task_playbook/SKILL.md) | 難しい多段タスクの進め方。検証の継ぎ目で分解し、機械的チェックで裏を取り、「情報量／コスト」で次の一手を決める |
| [template_first_api_building](template_first_api_building/SKILL.md) | ドキュメントの乏しいAPIに対しては、まず動く実例を手に入れ、実証済みの部品を棚卸ししてから組む |
| [silent_fallback_detection](silent_fallback_detection/SKILL.md) | 成功に見える失敗の検出。集計や成功ログではなく、生の出力そのものを標本検査する |
| [live_service_state_checks](live_service_state_checks/SKILL.md) | 稼働中サービスの実状態は、そのサービス自身の正本（DB・ログ・プロセス）で確認する。git の状態は手がかりにすぎない |
| [watcher_anomaly_detection](watcher_anomaly_detection/SKILL.md) | 見守りや長時間ジョブの異常検出。「生きている」ではなく「進んでいるか」で定義し、停滞は停滞として報告する |
| [local_hybrid_search](local_hybrid_search/SKILL.md) | ローカル検索の構築と評価。コサイン単独のベースラインを既知クエリで測ってから、字句信号（文字バイグラムBM25）を足して同じ物差しで比べる |
| [delegated_coding_job_verification](delegated_coding_job_verification/SKILL.md) | コーディングエージェントへの委任の前後検証。モデルの固定と事前プローブ、成果物の混入防止、納品の差分・競合チェック |
| [wakeword_streaming_evaluation](wakeword_streaming_evaluation/SKILL.md) | ウェイクワードモデルの評価は、本番のストリーミング経路で、実環境音の誤検出／時間まで測る |

## 関連

- [memory-method](https://github.com/ypsilonmeister/memory-method) — 永続メモリの書き方・読み方の規約（同シリーズの単体公開）

## 検証

`python3 -m unittest discover -s tests` で、README から全スキルを開けることと、Muse 固有のツール名や絶対パスが各スキル本文に入り込んでいないことを確認できます。

## License

MIT License. See [LICENSE](LICENSE).
