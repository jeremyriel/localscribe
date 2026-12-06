# Languages and translation

## Choosing the spoken language

Each project page has a **Spoken language** menu next to the Transcribe button.

- **Detect automatically** (the default) lets Whisper identify the language
  from the first 30 seconds of each recording. The detected language and its
  confidence are saved with the transcript and shown in the editor and in
  every export.
- **A named language** (about 100 are offered) tells Whisper what to expect.
  Choose one when a recording opens with music, noise or another language, or
  when detection gets it wrong. Exports record that the language was
  *selected* rather than *detected*.
- The choice is **remembered per project**. New projects start from
  **Settings > Language and vocabulary > Spoken language**.
- English-only models only accept English or automatic detection. Cantonese
  needs Large v3 or Large v3 Turbo. Local Scribe refuses other combinations
  and explains why.

## Translate to English

1. Make sure a translation-capable model is downloaded: **Small**,
   **Medium** or **Large v3** (or their Apple GPU versions).
   **Large v3 Turbo cannot translate**, and neither can English-only models.
2. On the project page, choose **Translate to English** under
   **What do you want to do?**
3. Set **Spoken language** to the recording's language if you know it.
4. If the selected model can't translate, a note offers **Use {model}** (which
   switches the global model) or a link to download one.
5. Click **Translate to English** on the row, or use the big button.

![Translate to English, with the spoken language set to Spanish](../assets/screenshots/languages/01-translate-to-english.png){ .shot }

The result opens in the editor as an **English translation**:

![A Spanish recording translated to English](../assets/screenshots/languages/02-translated-document.png){ .shot }

!!! warning "Translation is not a record of what was said"
    Whisper's translation is machine translation. Keep the original-language
    recording as your source of truth, and have translations checked by a
    fluent speaker before analysis.

### Translation is checked, not assumed

Whatever Whisper returns, Local Scribe checks the text on your computer and
records whether it is English, still the spoken language, or can't be told.
Text that isn't English is **never labelled a translation**:

- It keeps the plain `transcript.*` file names.
- Its header says **NOT an English translation**.
- The editor explains what happened.

A confirmed translation is exported as `translation-en.*` instead of
`transcript.*`.

### Nothing is overwritten silently

Running the other operation (or **Redo**) on a recording that already has a
result asks you to confirm first. The earlier result is kept in **Edit
history** and can be restored. Only one result is current at a time; there's
no side-by-side bilingual view.

## Known limitations

- Proofreading (spelling and slip checks) is **English-only**. It is switched
  off for other languages. **Next uncertain word** still works.
- A file that mixes languages is transcribed in one language, unless you turn
  on **Settings > Language and vocabulary > Allow language switching
  mid-file**.
- Chinese, Japanese, Thai, Lao, Burmese and Cantonese have no spaces between
  words. For them the word count is a **character count**, and captions break
  between characters.
- Right-to-left languages such as Arabic and Hebrew are marked right-to-left
  in the editor and in `.docx`. Plain-text and caption files carry no
  direction markup.
- Translation quality hasn't been validated on real recordings. Only English
  has an end-to-end validated workflow. See the
  [language support boundary](../reference/language-support.md).

**Next:** [The transcript editor](editor.md)
