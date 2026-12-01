# UIテンプレート（名前未定）

暗いグレーの土台に役割ごとの色を乗せる、自作Webアプリ用のUIテンプレート。
CSS（`bundle.css`）と、AIに読ませるスキル（`SKILL.md`）のセット。

## 使い方（AIに組ませる）

Claude Code と Codex のスキルとして入れておくと、「Webアプリ作って」と言うだけでこのテンプレートで組まれる。

```sh
# 入れる（1回だけ）
git clone https://github.com/rickyzx01/ui-template ~/.claude/skills/ui-template
mkdir -p ~/.codex/skills && ln -s ~/.claude/skills/ui-template ~/.codex/skills/ui-template

# 更新する
git -C ~/.claude/skills/ui-template pull
```

## 使い方（自分で読み込む）

`bundle.css` を1つ読み込むだけ。色・文字・大きさの設定もフォント（Inter と Noto Sans JP）も、すべてこの中に入っている。ファイルをプロジェクトに置くか、URLで読み込む。

```html
<link rel="stylesheet" href="bundle.css">
<!-- または -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/rickyzx01/ui-template@main/bundle.css">

<section class="region role-red">
  <div class="region-title">原文・翻訳</div>
  <p>本文</p>
  <button class="btn">コピー</button>
  <button class="btn-fill">翻訳する</button>
</section>
```

## 守ること

- ウィンドウ1つに、役割の色を1つつける（`region role-◯◯`）
- 本文には下地をつけない。ウィンドウに直接置く
- 色つきボタン（`.btn-fill`）は、1つのウィンドウに1つまで
- それ以外のボタンは `.btn`（色をつけないボタン）
- タブやチップで選んでいるものは `.is-on`
- 説明を補足するセカンダリラベルは非推奨。配置で説明・理解させられないのはレイアウトの問題なので、ラベルを足すのではなく配置を直す
- 文字は折り返す。ウィンドウからはみ出す要素を置かない
- 角は丸めない（ウィンドウもボタンも）
- 大きさを変えるときは、`--button-height` と `--space-window` だけを変える

## 余白の目安

決まりではなく目安。迷ったときに使う。ウィンドウの内側（16px）だけは `--space-window` で決まっている。

| 何と何の間か | 目安 | 例 |
| --- | --- | --- |
| 1つの項目の中の行 | 0（行の間隔だけ） | 件名とその下の「#1240 佐藤 5分前」 |
| ほぼ一体のペア | 4px | ラベルとその下の入力欄、見出しと横の小さい補足、くっつけて並べたアイコンボタン |
| 同じ並びの中 | 8px | ボタン・チップ・タブ同士、一覧の行同士 |
| 見出しと中身、まとまり同士 | 16px | 「チケット」と一覧、数字のカード同士、チャットの発言同士 |
| ウィンドウ同士、画面の端 | 16px | ダッシュボードのウィンドウの並び |
| ウィンドウの中の大きな区切り | 32px | 設定画面の「通知」「表示」の区切り |

## 役割の色

`role-red` 赤、`role-orange` オレンジ、`role-yellow` 黄、`role-lime` 黄緑、`role-green` 緑、`role-sky` 水色、`role-blue` 青、`role-purple` 紫、`role-pink` ピンク、`role-gray` グレー（共通・その他。何も指定しないときの既定）。

色つきボタンは、いちばん近い外側のウィンドウの色になる。

## 部品

どのクラスも単独で書けば使える（`.btn` と組み合わせる必要はない）。

| クラス | 何か |
| --- | --- |
| `.region role-◯◯` | ウィンドウ |
| `.region-title` | ウィンドウの見出し |
| `.region-scroll` | ウィンドウの中でスクロールする部分 |
| `.text-sub` | 補足の文字（時刻、名前など） |
| `.btn` | 色をつけないボタン |
| `.btn-fill` | 色つきボタン（ウィンドウの役割の色になる。グレーのウィンドウでは灰色） |
| `.btn-icon` | アイコンだけのボタン（正方形） |
| `.tab` / `.chip` | タブ・チップ。選んでいるものに `.is-on` |
| `disabled` / `.is-disabled` | 押せない状態（どのボタンにも使える） |

ボタンはすべて `<button>` でも `<a>` でも使える。

## 確認用のデモ

`python3 demo/build.py` で `demo/index.html`（ダッシュボードの見本）を作り直せる。テンプレートを変えたら、これをブラウザで開いて確認する。
