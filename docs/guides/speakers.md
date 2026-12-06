# Speakers

Local Scribe doesn't guess who is speaking. You set up a **speaker roster**
and assign each speaking turn yourself, which is quick with the number keys.
Names, tags and colours carry through to every export.

## Set up the roster

1. In the editor, open **Speakers** (side panel, or **Tools: Speakers**).
2. Set the number of speakers with **−** / **+**, or type a number (up to 12).
3. For each speaker:
   - type a **name** (a full name or a pseudonym), for example *Interviewer*;
   - check the short **tag** (up to 6 characters). It's generated from the
     name, for example *INT*, and you can edit it;
   - click the **colour swatch** to cycle through the colour-blind-safe palette.
4. Changes save automatically.

![The Speakers panel with three named speakers](../assets/screenshots/speakers/01-speaker-panel.png){ .shot }

Each row shows its **key number** (1 to 9) and how many turns are assigned to
it. **Remove** deletes a speaker; you'll be asked to confirm if turns are
assigned to them.

## Tag speaking turns

A **turn** is a run of consecutive segments by one speaker. Assign one in any
of these ways:

- **Click a tag chip** on the turn's header.
- **Press 1 to 9** while reading, playing or focused on a turn. A toast
  confirms, for example *"Turn assigned to Participant 01."*
- **clear** removes the assignment.

![Tagging turns with the speaker chips](../assets/gifs/speakers.gif)

![Colour-coded, tagged speaking turns](../assets/screenshots/speakers/02-tagged-turns.png){ .shot }

A speaker's name is printed **once per turn**, so a pause in the middle of
someone's talk breaks the paragraph without repeating their name.

## In exports

- Plain text, Markdown and Word: the speaker label starts each turn.
  **Settings > Output and captions > Speaker label** chooses the full name or
  the short tag.
- Captions (VTT/SRT): **Caption speaker label** chooses name, tag or none.
- JSON: speaker IDs, names and assignments.

## Tips

- Use pseudonyms in the roster when the export will be shared, for example
  *P01* rather than a real name.
- Unassigned turns appear in [Review Mode](review-mode.md) under
  **Unassigned speakers**, so none are missed.

**Next:** [Find, replace and proofreading](find-replace-and-proofreading.md)
