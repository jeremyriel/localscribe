# Find, replace and proofreading

## Find and replace

1. Press <kbd>Ctrl</kbd>+<kbd>F</kbd> (<kbd>Cmd</kbd>+<kbd>F</kbd> on a Mac), or
   click **Find** above the transcript.
2. Type in **Find in this transcript**. Matches are highlighted, and the
   counter shows *"2 of 7"*.
3. Move between matches with **↑** / **↓**, or <kbd>Enter</kbd> /
   <kbd>Shift</kbd>+<kbd>Enter</kbd>.
4. Type the replacement in **Replace with**, then:
   - **Replace** changes the current match, or
   - **Replace all** changes every match, after you confirm.
5. Options: **Match case**, **Whole word** and **Regular expression**. With a
   regular expression, `$1` refers to a captured group.
6. Close with **×** or <kbd>Esc</kbd>.

![Find and replace in action](../assets/gifs/find-replace.gif)

![Find and replace with matches highlighted](../assets/screenshots/find-replace/01-findbar.png){ .shot }

!!! tip "Undoable"
    **Replace all** saves a revision first. If it changed more than you
    expected, restore the previous version from **Edit history**.

**Shortcut:** double-click any word in the transcript to open Find with that
word filled in.

## Proofreading (English)

For English transcripts, Local Scribe underlines two kinds of problem as you
work:

| Underline | Meaning | Examples |
|---|---|---|
| **Red** | Not in the dictionary | Misspellings, unusual names |
| **Blue** | Probable transcription slip | Doubled words ("the the"), repeated-phrase loops, *a*/*an* mismatches, spacing slips, a lost capital at the start of a sentence |

It deliberately doesn't check grammar. People speak in fragments and false
starts, and "fixing" that would change your data.

### Fix or accept a flagged word

1. **Right-click** the underlined word.
2. Choose a **suggestion**, or:
   - **Add to this document**: accept the word in this transcript only;
   - **Add to project glossary**: accept it everywhere in the project (and
     help future transcription);
   - **Ignore here**: dismiss this one instance.

![Right-click menu on a flagged word](../assets/screenshots/find-replace/02-proofread-menu.png){ .shot }

**Next flag** (with its count badge) steps through every flag in the
transcript.

### Settings

In **Settings > Proofreading**:

- **Check spelling** turns the red underlines on or off.
- **Check for transcription artefacts** turns the blue underlines on or off.
- **Suggestions to offer** sets how many corrections the menu lists (0 to 10).

The dictionary is a bundled 124,000-word English list (SCOWL) that accepts
both American and British spellings. Proofreading is switched off for
non-English transcripts and English translations whose language couldn't be
confirmed.

**Next:** [Review Mode](review-mode.md)
