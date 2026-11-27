# 一般事業主行動計画を作り、両立支援のひろばで公表するClaudeスキル

Claudeが、一般事業主行動計画（次世代育成支援対策推進法）を作り、厚生労働省の「両立支援のひろば」への登録を、ブラウザを操作して進めます。

作成：あくつ行政書士事務所

## Claudeがすること
1. 行動計画に必要なこと（会社の情報・目標・対策）を、1つずつ質問します。
2. 答えから、行動計画のWordとPDFを作ります。
3. Chromeを操作して、両立支援のひろばを開き、会社の情報と計画の本文を入力します。最後の確認画面で、入力した内容を1項目ずつ照合します。
4. 掲載されたら、会社のページのURLを探して渡します。補助金の申請画面に入れるURLです。

## ご自身で行うこと
- 利用規約への同意
- ログインIDとパスワードの入力、メールで届くURLとワンタイムパスワードの入力
- 「管理コード」の書き写し
- 最後の［登録する］ボタン

## 準備
1. Chromeに、Claude in Chrome（拡張機能）を入れて、Claudeとつなぎます。分からない時は、Claudeに「Chromeの設定を案内して」と頼めば、Claudeが1つずつ案内します（スキルの手順0）。
   - Claudeの有料プラン（Pro・Max・Team・Enterprise）で使えます。
   - 拡張機能：https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn で［Chromeに追加］を押し、今Claudeを使っているのと同じアカウントでログインします。
   - Claude Code の場合は `claude --chrome` で起動します。デスクトップアプリの場合は「設定」→「カスタマイズ」→「コネクタ」→「Claude in Chrome」をオンにします。
2. このスキルを、Claudeに入れます。
   - Claude Code の場合（このページのリンクから選んで入れます）：
     ```
     /plugin marketplace add WellConsultant/koudou-keikaku-hiroba-skill
     /plugin install koudou-keikaku-hiroba@akutsu-skills
     ```
     `/plugin` を開いて、一覧から「koudou-keikaku-hiroba」を選んで入れることもできます。
   - claude.ai の場合：`skills/koudou-keikaku-hiroba` フォルダをZIPにして、設定画面の「スキル」からアップロードします。
3. Claudeに「一般事業主行動計画を作って、両立支援のひろばで公表して」と頼みます。

## 注意
- ひろばの画面は変わることがあります。ログイン後の画面は、2026年11月の時点で、公式資料の画面イメージでしか照合できていません。
- ブラウザ操作が途中で止まった時は、`skills/koudou-keikaku-hiroba/assets/配布用_テンプレート一式/4_公表手順書.md` の手順で、続きを進められます。
