# githubbot for appdesign

[Arbeit2025/githubbot](https://github.com/Arbeit2025/githubbot) のローカル分類ロジックを利用。MIT表記は bot/LICENSE を参照。Python 3.11以上、追加依存なし。

```sh
python -m bot.triage --kind issue --title "配色の不具合" --body "仕様のコントラスト検証で問題が発生しました"
python -m bot.triage --kind pr --title "ドキュメント追加" --files README.md,test_githubbot.py --lines 80
```

JSONで推奨ラベルとその理由を返す。実リポジトリへの適用は所有者または承認された担当者が行う。Actionsの月間利用枠を消費しないローカル運用。監視・自動マージ・自動クローズは有効化していない。ラベル一覧は .github/labels.json。将来明示的にActionsを導入する場合は.github/labeler.ymlを活用できる。
