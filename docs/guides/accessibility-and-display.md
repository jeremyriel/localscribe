# Accessibility and display

Local Scribe targets **WCAG 2.1 Level AA**, and it is tested automatically for
it on every change (see [Accessibility (WCAG 2.1 AA)](../accessibility.md)).
This page covers the options you can adjust yourself.

## Lexend reading font

[Lexend](https://www.lexend.com/) is a free typeface designed to reduce visual
stress and improve reading fluency. Some readers, including some people with
dyslexia, find it easier to read.

1. Open **Settings > Application > Accessibility and display**.
2. Tick **Use the Lexend reading font**.
3. Click **Save settings**.

The whole interface, including transcript text, switches to Lexend.
Timestamps and code stay monospaced. Lexend is bundled with Local Scribe, so
nothing is downloaded and it works offline.

![Settings: Accessibility and display](../assets/screenshots/settings/05-accessibility-display.png){ .shot }

![The transcript editor with Lexend turned on](../assets/screenshots/editor/07-lexend.png){ .shot }

## Transcript text size

In the transcript editor, use the **A−** and **A+** buttons beside **Find** to
make the transcript text smaller or larger, in 10% steps from 80% to 200%.

- The size is remembered for every transcript and survives restarts.
- You can also set it in **Settings > Accessibility and display > Transcript
  text size (%)**.
- Your browser's own zoom (<kbd>Ctrl</kbd>/<kbd>Cmd</kbd> + <kbd>+</kbd>)
  still works on every page, and the layout reflows at 200% zoom.

![Larger transcript text](../assets/screenshots/editor/05-text-size.png){ .shot }

![A− and A+ resize the transcript text](../assets/gifs/text-size.gif)

## Keyboard use

Everything can be operated from the keyboard.

- **Skip to main content** is the first Tab stop on every page.
- The editor has playback, zoom and speaker shortcuts. See
  [Keyboard shortcuts](keyboard-shortcuts.md).
- The waveform time ribbon is a keyboard-operable slider.
- Playback shortcuts pause while you type, so <kbd>Space</kbd> types a space
  in a text field.

## Colour and contrast

- Text meets at least 4.5:1 contrast, and controls and focus outlines meet
  3:1.
- Speaker colours use the colour-blind-safe Okabe–Ito palette. Every speaker
  also has a visible text tag, so colour is never the only cue.
- **Windows High Contrast** and other forced-colours modes keep focus
  outlines and control borders visible.
- If your system asks for **reduced motion**, animations are turned off.

## Screen readers

Live status messages, such as saving, progress and toasts, are announced
politely, and the waveform announces its playback position. Report any problem
you find through
[GitHub issues](https://github.com/TRAILblazer-Lab-UIC/localscribe/issues).
