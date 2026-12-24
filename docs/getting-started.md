# appdesign 利用ガイド

## 1. 準備

- Python 3.11以上。追加のPythonパッケージ不要。
- Gitを利用する場合はリポジトリをclone（ZIPで取得して展開しても可）。
- 取得後、`appdesign_core.py` のあるフォルダでターミナルを開く。

```bash
python --version
python appdesign_core.py --help
```

Windowsでは `py -3`、macOS/Linuxでは `python3` で起動できる場合もあります。リポジトリにアクセスできることと、利用許諾の範囲を確認してください。

## 2. デザイン候補を比較する

```bash
python appdesign_core.py shortlist --name MyApp --category "学習・記録" --platform "iOS / SwiftUI" --purpose "学習時間を記録する"
```

標準出力にJSONが表示されます。各候補の `id`、名称、ムード、色、レイアウト、色ペアの確認結果を比較します。comparison_urlは外部ギャラリーを参照するためのリンクです。CLI自体はサイトにアクセスしません。

カテゴリ：学習・記録、創作・読書、地図・監視、AI・業務、生活・習慣、その他。

プラットフォーム：Web、iOS / SwiftUI、Android、React Native / Expo、Flutter、その他。

## 3. 選んだデザインの仕様を作る

```bash
python appdesign_core.py spec --name MyApp --category "学習・記録" --platform "iOS / SwiftUI" --style coast --purpose "学習時間を記録する" --requirements "既存の記録機能を保持"
```

`--style` には、手順2で表示された候補のidを指定してください。出力を確認し、対象プロジェクトのDESIGN.mdに反映します。既存ファイルがある場合は上書きせず、内容を比較して必要箇所だけ統合します。新規ファイルへ保存する場合は、存在しないファイル名を選んで出力をリダイレクトしてください。

## 4. 開発AI向けの依頼文を作る

```bash
python appdesign_core.py prompt --name MyApp --category "学習・記録" --platform "iOS / SwiftUI" --style coast
```

出力された依頼文を、ChatGPT、Codex、その他の開発AIに渡して利用できます。アプリの実ファイルを確認できる環境なら、採用仕様に基づく実装・テストまで依頼できます。AIとの自動通信や課金はCLIでは行いません。

スキルを使う場合は [SKILL.md](../skills/ui-design-workflow/SKILL.md) を参照するか、利用する開発AIが対応する場合にそのスキルフォルダを登録してください。登録に対応しない環境では文書として渡せます。登録後の利用可否は各製品の仕様・設定によります。

## 5. Pythonから呼び出す

リポジトリのフォルダをPythonのモジュール検索パスに含めたうえで、以下のように呼び出せます。

```python
from appdesign_core import Brief, shortlist, design_spec, ai_prompt

brief = Brief.parse({
    "name": "MyApp",
    "category": "学習・記録",
    "platform": "Web",
    "purpose": "学習時間の管理",
    "requirements": "既存操作を維持する",
})
options = shortlist(brief)
style_id = options["styles"][0]["id"]
print(design_spec(brief, style_id))
print(ai_prompt(brief, style_id))
```

## 6. 注意点

- 仕様書は提案です。人間または担当AIが採用・実装・検証してください。
- 本番のユーザーデータやAPIキー等を入力しないでください。AIに仕様を渡すときも情報共有範囲を確認してください。
- 参照先の画像・字体・UIをそのまま転載せず、権利を個別に確認してください。
- コントラストの数値確認はアクセシビリティ検証の一部です。実画面の文字サイズ、操作性、読み上げ、フォーカス、画面サイズ等を別途確認してください。
