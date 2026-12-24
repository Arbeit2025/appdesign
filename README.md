# appdesign

[![CI](https://github.com/Arbeit2025/appdesign/actions/workflows/ci.yml/badge.svg)](https://github.com/Arbeit2025/appdesign/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/github/license/Arbeit2025/appdesign)](LICENSE)

Web・モバイルアプリのUI/UXを設計するための共通デザインツールです。プロジェクトに合ったデザイン候補を比較し、配色・レイアウト・アクセシビリティを含む仕様書（DESIGN.md）と開発AI向けの依頼文を作成できます。

## 特徴

- 6種類のオリジナルデザイン方向から、用途別に3候補を提案
- セマンティックカラー5組のコントラストを計算
- デザイン仕様書・AI向けプロンプトの生成
- Web、iOS/SwiftUI、Android、React Native/Expo、Flutter等を想定
- Python 3.11以上・追加依存なし。CLIはネット接続・APIキー・AIアカウント不要
- [開発AI向けスキル](skills/ui-design-workflow/SKILL.md)により、既存画面を確認して採用仕様を実装・検証する流れを支援

CLIは仕様を作るツールであり、アプリの画面を単独で自動実装するものではありません。コントラスト確認は色ペアの簡易判定であり、アクセシビリティ全体の適合を保証しません。

## クイックスタート

GitHubから取得し、MITライセンスの条件に従って利用できます。

```bash
git clone https://github.com/Arbeit2025/appdesign.git
cd appdesign
python appdesign_core.py shortlist --name MyApp --category "学習・記録"
python appdesign_core.py spec --name MyApp --category "学習・記録" --style coast
python appdesign_core.py prompt --name MyApp --category "学習・記録" --style coast
```

Windowsでは環境に応じて `py -3`、macOS/Linuxでは `python3` を使ってください。

詳しい導入方法、出力の意味、Python API、AIでの利用は [使い方ガイド](docs/getting-started.md) に説明しています。CLIは標準出力のみで既存ファイルを書き換えません。

## 開発AIで使う

このリポジトリの `skills/ui-design-workflow/SKILL.md` を対応する開発AIに読み込ませ、対象プロジェクトの現在のコード・画面・DESIGN.mdを確認したうえで、次のように依頼してください。

> UIデザインワークフローを使用し、このアプリに合う3つの候補を比較してください。採用案をDESIGN.mdに整理し、既存機能とデザイン規則を保持して実装・検証してください。

スキルの登録機能が使える環境では、公式手順に従ってスキルフォルダを登録できます。登録方法は利用環境により異なります。ChatGPTなどで文書として参照するだけでも利用できます。AIサービスの利用制限や料金は別途適用されます。

## テストと開発

```bash
python -m unittest -v
```

- [開発ルール](AGENTS.md) / [変更手順](CONTRIBUTING.md) / [セキュリティ](SECURITY.md)
- [更新履歴](CHANGELOG.md) / [開発記録](DEVELOPMENT.md)
- [githubbot](https://github.com/Arbeit2025/githubbot)：Issue・PRを自動分類。ローカル確認方法は [bot/README.md](bot/README.md)
- [標準ラベル定義](.github/labels.json) / Issue・PRテンプレート

## 参照と権利

- [Stringers UI styles](https://stringers.io/en/styles/)
- [Stringers GitHub](https://github.com/komako-workshop/stringers)（2026-12-24にMITライセンス確認）
- [公式仕様利用ガイド](https://stringers.io/en/guides/design-md-claude-code-cursor/)

本ツールのパレット、レイアウト方針、文章は独自案です。Stringersは着想用の外部参考であり、カタログ全体の複製、完全なスタイルの再現、素材の同梱を行っていません。参照先の画像、フォント、コード等は個別の権利を確認してください。appdesignはStringersの公式製品ではありません。

appdesign本体は [MITライセンス](LICENSE) に基づき提供します。同梱githubbotのコードには個別に [MITライセンス](bot/LICENSE) が適用されます。第三者の参照素材にはそれぞれの利用条件が適用されます。
