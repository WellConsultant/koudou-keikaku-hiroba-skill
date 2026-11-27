# 一般事業主行動計画を作り、両立支援のひろばで公表するClaudeスキル

一般事業主行動計画（次世代育成支援対策推進法）を作り、厚生労働省の「両立支援のひろば」で公表するまでを、Claude と一緒に進めるためのスキルとテンプレートです。

作成：あくつ行政書士事務所

## Claudeを使わずに使う場合
`skills/koudou-keikaku-hiroba/assets/配布用_テンプレート一式/` の5つのファイルを、`0_はじめにお読みください.md` から順に使います。

## Claude Code で使う場合
1. このリポジトリを取り込みます。
   ```bash
   git clone https://github.com/WellConsultant/koudou-keikaku-hiroba-skill.git
   ```
2. `skills/koudou-keikaku-hiroba` フォルダを `~/.claude/skills/` に入れます。
   ```bash
   cp -R koudou-keikaku-hiroba-skill/skills/koudou-keikaku-hiroba ~/.claude/skills/
   ```
3. Claude Code に「一般事業主行動計画を作って、両立支援のひろばで公表したい」と頼みます。Claude in Chrome があれば、ひろばの画面の入力もClaudeが行います（ログインIDとパスワードの入力と、最後の［登録する］ボタンは本人が行います）。

## Claude（claude.ai）で使う場合
`skills/koudou-keikaku-hiroba` フォルダをZIPにして、claude.ai の設定画面の「スキル」からアップロードします。

## 注意
- 法令・期限・画面の手順は変わることがあります。使う前に、最新の公式サイトで確かめます。
- ログインID・パスワードは、会社の担当者が自分で決めて、自分で入れます。
