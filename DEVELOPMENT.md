# 2026-12-24 v0.1.0
- 個人スキルの実体を skills/ui-design-workflow/ に移植（元の登録済みスキルは変更なし）。
- 独自デザイン6種類、カテゴリ別3候補、Stringers参考比較リンク、DESIGN.md/AI向けプロンプト、簡易コントラストチェックを実装。
- Python 3.12環境で `python -m unittest -v` 4件合格。6カテゴリ×各3候補の生成と全候補の5色ペア確認、不正入力、仕様の要件保持を含む。
- Stringersの公開ギャラリーや外部素材を複製していない。公式パッケージのインストールや全カタログの同期、既存のアプリの画面変更は未実施。

# 2026-12-25 リポジトリ運用整備
- AIcommunicate・PlotBox・githubbotを参照し標準ラベル、Issue/PRテンプレート、開発・セキュリティ・変更履歴を整備。
- githubbotのMITライセンス付きローカル分類を導入。Actionsは自動起動しない。
- Pythonで既存4件＋bot4件の計8件合格。shortlist/spec/promptのCLIと分類CLIの実行を確認。コアとスキルは変更なし。
