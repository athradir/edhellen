# Edhellen — Elvish for the Everyday Hobbit
*Made in the Shire · Translated from the Common Speech*

Unofficial fan-created learning material for Sindarin and practical Neo-Sindarin. Not an official Tolkien publication, nor endorsed by the Tolkien Estate. The Shire framing is fictional; explanations and exercises are original teaching materials.

## Update the existing app (日本語)

1. ZIPを解凍します。GitHubの https://github.com/athradir/edhellen を開き、現在Pagesで使っているブランチ・公開フォルダー（通常はmainのルート）を確認します。
2. **Add file → Upload files** を選択し、解凍したフォルダーの中身をアップロードします。ZIP自体や外側のフォルダーではなく、index.htmlが既存のindex.htmlと同階層になるようにしてください。manifest.json、sw.js、data.js、style.css、app.js、アイコン、README、docsなどを同じ構成で保存します。
3. 「Edhellen — new edition」などのコミットメッセージで Commit changes を押します。Pagesのデプロイ完了を待ちます。
4. Androidで https://athradir.github.io/edhellen/ をオンラインで開いて一度再読み込みし、既存のアプリを閉じて開き直します。初回は教材ファイルの保存を待ってください。
5. 更新後、学習記録、コース、語彙帳、オフライン学習を確認します。新しいインストールを作る必要は原則ありません。

同じGitHub PagesのURL、同じ端末・Chromeプロファイルで更新してください。公開版v1、添付v2で使われていた学習記録は新しい記録形式へ移行する設計です。旧版のレッスン番号と新しいコースの内容は異なるため、旧レッスンの達成は履歴として残し、新レッスンを根拠なく修了済みにはしません。XP、学習日、保存語、苦手語は移行可能な範囲で引き継ぎます。

**サイトデータの削除やアンインストールは先に行わないでください。** 新版のProfileでバックアップを保存できます。Androidのランチャーアイコンの反映だけはChrome/Android側の更新タイミングに依存します。反映に時間がかかったり、再インストールが必要になる端末もあります。その場合も先に学習記録をバックアップしてから操作してください。

## How to use it

- Home: choose a course, a series or a daily selection. All material is available at any time.
- Learn: choose any unit or lesson, read the examples and complete the tap-based exercises.
- Review: revisit difficult questions, with spaced review where possible.
- Saved / Word Hoard: search Sindarin or English and save useful words.
- Your Journey / Profile: see study records, set an achievable daily goal, back up or restore progress.

No signing in, paid API, or internet account is required. After a successful first online load the main content is cached locally. The app intentionally does **not** use English speech synthesis to model Sindarin pronunciation.

## Pronunciation

Edhellen uses the learner-friendly notation chosen by the owner, not English pronunciation or IPA. In Sindarin spelling, the six vowels are a, e, i, o, u, y; the keys in the learning notation are ah, eh, ee, oh, oo, ü. Diphthongs ai, ei, ae, oe, au, ui are kept within one syllable and represented as igh, ay, aheh, oheh, ow, ooee. Acute accents mark long vowels and become ':', circumflexes become '::'. Upper-case marks the stressed syllable; hyphens separate syllables. Pronounce r with the tip of the tongue. Initial i before a vowel can be a y-like glide. The text notation is an approximation, not an audio recording; actual sound and word stress depend on Tolkien's writing conventions and sometimes on interpretation. See the pronunciation series and the source notes.

## Maintain or expand the app

The interface and lesson logic are separate from the curriculum data. `data.js` is a JavaScript assignment to `window.EDHELLEN` containing three arrays: words, lessons, series. The data structure can be edited locally; no build step is required. Keep each item ID stable. New items should have new IDs. The vocabulary field references terms from the shared Word Hoard. Distinct meanings of homographs are stored separately. The source field includes dictionary or grammar sources. `sw.js` caches the files; change its CACHE value on each release to remove older caches. Do not reuse lesson IDs for unrelated material. For any newly added local asset, include its relative path in the service worker's FILES list.

The optional maintenance material in docs includes the pronunciation mapping and source notes. This is supplementary; the ZIP is already usable without installing programming tools.

## Licence and sources

Lexical entries and related linguistic data adapted from Paul Strack, **Eldamo: An Elvish Lexicon**, v0.8.14 (© 2008–2026 Paul Strack), under CC BY 4.0. See https://eldamo.org/ and https://creativecommons.org/licenses/by/4.0/. Pronunciation rules and teaching examples are adaptations and original explanations, not Tolkien's official course. Tolkien's constructed languages and Middle-earth remain associated with the rights holders. The supplied icon has been used with the original lettering intact.

Preferred teaching references: Eldamo's current [Sindarin grammar index](https://eldamo.org/content/grammar-indexes/grammars-s.html), [basic grammar](https://eldamo.org/content/words/word-1765108261.html), [pronunciation and transcription](https://eldamo.org/content/words/word-4127298049.html), and [stress](https://eldamo.org/content/words/word-2360883551.html). The Neo-Sindarin portions follow one consistent reconstruction policy where possible; some structures cannot be established from Tolkien's surviving writing. Uncertainty is indicated in the notes rather than claimed as confirmed. See docs for source and editorial decisions.


## Contents and validation

- **90 course lessons + 244 independent articles = 334 modules**
- 1,493 dictionary records (1,407 distinct written forms), 1,196 tap-based exercises.
- [Content catalogue](docs/content-catalogue.md) lists all modules. [Test results and limitations](docs/test-results.md) records the verified and unverified items. The source and editorial notes are in docs.
