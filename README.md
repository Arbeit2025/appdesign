# appdesign

はまなの個人開発で共用する UI デザイン基盤。ChatGPT/Codex に登録した **アプリUIデザインワークフロー** を独立リポジトリに収録し、Python だけで利用可能な仕様生成エンジンを追加しました。

## v0.1
- [元のスキル](skills/ui-design-workflow/SKILL.md)：デザイン候補の比較、採用仕様の固定、変更範囲と検証の手順。
- appdesign_core.py：6種類の独自デザイン方向、アプリ分類別の3候補、検証済みの Stringers 参照候補を並べたリンク、色ペアのコントラスト、DESIGN.md と AI 向け依頼文の生成。
- オンラインの Stringers 全カタログの複製・スクレイピングは行わず、公式ギャラリーを参照。選択したスタイルに応じ、実アプリの画面を調査して固有のデザインに適応する。
- designAI はこのエンジンを同梱して利用する。パッケージ導入・ネット接続なしで動作。

Python 3.11以上（追加依存なし）。

```bash
python appdesign_core.py shortlist --name Studylog --category "学習・記録"
python appdesign_core.py spec --name Studylog --category "学習・記録" --style coast
python appdesign_core.py prompt --name Studylog --category "学習・記録" --style coast
python -m unittest -v
```

プロジェクトの DESIGN.md を更新する前にユーザー承認済みの既存仕様を確認してください。CLI は標準出力のみで既存ファイルを変更しません。

## 参照と権利
- [Stringers UI styles](https://stringers.io/en/styles/)
- [Stringers GitHub](https://github.com/komako-workshop/stringers)（2026-12-24にMITライセンス確認）
- [公式仕様利用ガイド](https://stringers.io/en/guides/design-md-claude-code-cursor/)

appdesign のパレット、レイアウト方針、文章は独自案です。参考リンクは公式リポジトリに掲載されるスタイル名から選びました。外部スタイルを完全に取り込んだものではありません。外部の画像、フォント、コードを持ち込む場合は個別の利用条件を確認してください。元の個人スキルは別途登録済みで、本リポジトリのスキルファイルはそのコピーです。

## リポジトリ運用

- [開発ルール](AGENTS.md) / [変更手順](CONTRIBUTING.md) / [セキュリティ](SECURITY.md)
- [更新履歴](CHANGELOG.md) / [開発記録](DEVELOPMENT.md)
- [githubbot](bot/README.md)：Issue/PRのラベル分類をローカル実行（Actionsの自動実行なし）。
- [標準ラベル定義](.github/labels.json) / Issue・PRのテンプレート
