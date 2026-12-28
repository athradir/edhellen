# Edhellen — Validation and known limitations

## Content checks
- 90 course lessons across all 12 units. Independent series: 30 Everyday, 43 Grammar, 15 Pronunciation, 20 Stories, 20 Common Mistakes and 116 Word of the Day (244 total).
- 334 unique module IDs and titles, 860 model lines/expressions, 1,196 exercise records (901 choice, 148 order, 147 match). 319 exercises in the main course. Every module has explanations, examples, vocabulary links, exercises, a summary and source references. All 1,196 answer keys validated.
- 1,493 lexical records, 1,407 distinct written forms (headwords, forms and phrases; homonyms intentionally separate). 773 records have a non-identical phrase or inflection example, 136 have a clearly labelled lexical example; the remaining entries deliberately omit an example instead of inventing one. WOTD has 116 topics with 91 worked phrase/sentence examples; the other 25 use labelled vocabulary and English context. Common words and patterns recur intentionally in different lessons for reinforcement; no duplicate module titles or IDs, and no duplicate question IDs within a module. Some questions repeat in review or other series deliberately.
- All module vocabulary references resolve in the shared dictionary. All 1450 distinct Eldamo entry-page IDs matched the downloaded v0.8.14 XML; three further category/index references are included. External source URLs were not individually live-loaded (some direct web access is blocked). The source and explanation of the Neo-Sindarin choices can be found in the attached documentation.

## Tested app
Actual headless Chromium browser with a mobile-equivalent viewport of 320 × 680 px:
- Every one of the 334 modules opened offline. No horizontal overflow or JavaScript page errors were observed.
- 1,196/1,196 answer keys passed the real quiz engine.
- Interactive taps for choice, ordering and matching, incorrect-answer feedback, leaving and resuming a quiz, lesson completion, XP, daily target, history, word search, saving favourites, learned-word status and due review passed representative interaction tests.
- JSON record export, restore, and recovery backup passed tested interactions. v1 and v2 progress import were tested. Legacy completion titles are preserved without falsely marking new lessons complete.
- Simulated same-origin installation of published v1 followed by updated files; the new service worker installed, old cache was removed, old local learning data retained and the updated application reopened offline.
- Final manifest retains start_url and scope; icons 192×192, 512×512, and full-bleed maskable 512×512 are valid PNGs. Original supplied lettering preserved. The gold artwork fits the central circle with radius 36.7% of image width (safe-zone radius 40%). Checked circular and rounded-square previews.

## Not verified / limitations
- Physical Android device installation, WebAPK/launcher icon refresh and behaviour on every Android browser were not tested. The browser test emulates small-screen layout; it is not the physical phone. A refresh of the installed icon may take time.
- No Sindarin TTS or recordings, as requested: using English speech synthesis would give misleading pronunciations.
- Sindarin is an incomplete constructed language with varying published conceptions. The course follows Eldamo's current Neo-Sindarin recommendations and the supplementary references. Reconstructed forms, approximate respelling, and examples are pedagogical and have not been independently reviewed by a specialist/native speaker (there are no native Sindarin speakers). Not all possible irregular forms, modern idioms or alternative analyses can be verified. No claim that every sentence is an attested Tolkien sentence.
- Some dictionary entries omit forms or sentence examples where the available sources do not establish them. Word Hoard data are selected/adapted from the licensed source; example noun phrases and many lesson sentences are newly constructed under the described rules.
- GitHub Pages production deployment has not been made. No remote files were changed.
