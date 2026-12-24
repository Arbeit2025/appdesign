# githubbot for appdesign

[Arbeit2025/githubbot](https://github.com/Arbeit2025/githubbot) のローカル分類ロジックを利用。MIT表記は bot/LICENSE を参照。Python 3.11以上、追加依存なし。

```sh
python -m bot.triage --kind issue --title "配色の不具合" --body "仕様のコントラスト検証で問題が発生しました"
python -m bot.triage --kind pr --title "ドキュメント追加" --files README.md,test_githubbot.py --lines 80
```

JSONで推奨ラベルと理由を返すローカルCLIに加えて、公開リポジトリでは `.github/workflows/githubbot.yml` が公式githubbot Action v1（コミット固定）を起動し、Issue・PRのラベルを自動付与します。23標準ラベルは `.github/labels.json` を参照。PRの分類ではPR側コードを実行しません。CIで単体テストを実行し、DependabotはActionsの更新提案だけを行います。自動マージ・自動クローズは無効です。

公開リポジトリの既定の安全設定に従い、ラベルの自動付与は新規Issueと同一リポジトリ内の非Dependabot PRを対象とします。フォークからのPRとDependabot PRは、読み取り専用トークンのため自動付与を行わず、必要に応じてメンテナーが付与します。CIは別途実行します。
