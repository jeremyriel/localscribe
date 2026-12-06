# De-identification assistance

The **De-identification review assistance** panel flags text that *might* be
an identifier and lets you replace each finding with a visible token, one
explicit decision at a time.

!!! danger "Assistance, not anonymisation"
    Findings can be missed or wrong. This tool doesn't anonymise or
    de-identify a transcript, and doesn't guarantee compliance with any law,
    regulation or policy. **Names are not detected automatically**; add a
    custom pattern for the names you need to find. Always review the whole
    transcript, and follow your organisation's approved process.

## Scan

1. Open **De-identification review assistance (assistive flags only)** in the
   side panel.
2. Choose what to look for. All are ticked by default:
   **Email**, **Phone**, **Possible SSN**, **Dates**, **IP address**,
   **Possible street address** and **Web address**.
3. Optionally add **custom patterns**, one per line, as `label: regular
   expression`. For example:

    ```text
    Name: \b(Marisol Okafor|Delgado)\b
    School: Jefferson Elementary
    Patient ID: \bPT-\d{6}\b
    ```

4. Click **Scan for possible identifiers**.

![De-identification findings with Replace and Skip](../assets/screenshots/deid/01-deid-results.png){ .shot }

## Decide on each finding

Each finding shows its label, the matched text and the segment. Then:

- **Replace** swaps the text for a numbered token such as `[NAME_001]`,
  `[DATE_002]` or `[EMAIL_001]`. The token name comes from the label.
- **Skip** leaves the text as it is and records the decision.
- **Undo replacement** restores the original text, as long as the token
  hasn't been edited since.

Counts at the top show **Flagged**, **Resolved** and **Skipped**. Each Replace
or Undo creates a transcript revision.

## Where the record is kept

The replacement map (which token stands for which text) and the findings
report are stored **only on this computer**, in the recording's
`deidentification.local.json`. They are **excluded** from `.lsproj` archives
and `.lsreview` packages.

!!! warning "Earlier revisions"
    A project archive can still contain **earlier transcript revisions** from
    before you made replacements. Inspect the archive and follow your approved
    process before sharing it.

**Next:** [Validation sign-off](validation.md)
