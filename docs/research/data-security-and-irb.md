# Research data, security and IRB

This page helps researchers, IRB reviewers and IT or security offices
understand how Local Scribe handles data. It describes the software's
behaviour. **It is not legal or compliance advice.** You remain responsible
for following your IRB protocol, data-use agreements, institutional policy and
applicable law.

## Summary for an IRB application or data-management plan

You may adapt this text to describe your study:

> Audio and video recordings will be transcribed with Local Scribe (version
> X.XX), free and open-source software developed at the University of Illinois
> Chicago TRAILblazer Lab. Local Scribe runs OpenAI Whisper speech-recognition
> models entirely on the study computer. Recordings and transcripts are not
> transmitted to any third-party transcription service, and the software has
> no user accounts, telemetry or cloud storage. After the one-time model
> download, the software's offline lock will be enabled, which blocks all
> outbound network connections from the application. Machine transcripts will
> be reviewed and corrected by trained study personnel against the original
> audio. Data will be stored on [encrypted, institution-managed device /
> approved storage], per the study's data-security plan.

## What stays on the computer

| Data | Leaves the computer? |
|---|---|
| Recordings (audio/video) | **No.** Only if you deliberately export an archive or review package with media, or back up to a synced folder |
| Transcripts, edits, speakers, notes | **No.** Same deliberate exceptions |
| Usage information or telemetry | **None is collected** |
| Model files | Downloaded **to** the computer once, from Hugging Face |
| Update check | Optional. One request to GitHub's public releases API, with no data about your projects. Off while the offline lock is on |

## How the protections work

- **No third-party processing.** Transcription runs inside the Local Scribe
  process on your own CPU or GPU. There's no vendor, no API key and no data
  processing agreement needed.
- **Offline lock.** When on, every non-loopback network connection from the
  application process is refused at the socket level. That includes model
  downloads, update checks and backups to synced folders.
- **Loopback only.** The interface is served on `127.0.0.1` and isn't
  reachable from other computers. Requests from other local applications are
  rejected.
- **No external assets.** The interface loads no fonts, scripts, stylesheets
  or images from the internet. This is enforced by an automated test.
- **Plain files.** There's no database. Projects are folders of JSON, media
  and documents that you control.
- **Provenance.** Exports record the model, language, review status,
  investigator and protocol number.
- **Validation trail.** [Validation sign-off](../guides/validation.md) records
  who reviewed each transcript and when.
- **Recovery safeguards.** Deleting asks about snapshots, and edit history
  keeps prior versions.

## What Local Scribe does not do

- It does **not encrypt** your disk or files. Use full-disk encryption
  (BitLocker, FileVault, LUKS) or an encrypted volume approved by your
  institution.
- It does **not control access** to the computer. Use your institution's
  account, screen-lock and device-management policies.
- It does **not guarantee de-identification.** The
  [de-identification assistant](../guides/de-identification.md) flags
  possible identifiers for human review only.
- Exported archives and review packages are **not encrypted**.
- Machine transcripts **contain errors**, some of them plausible-sounding. A
  human pass against the audio is needed before analysis or quotation.
- **Translation** is machine translation, not a record of what was said.

## Sensitive files to protect

Treat these as protected data, because they contain participant content:

- the `projects/` folder, including `.snapshots/`;
- the `logs/` folder (the application log records transcript text);
- exported `.lsproj`, `.lsreview`, `.zip` and transcript files.

`deidentification.local.json` holds the mapping from tokens back to original
text. It is never included in exports, but it stays on the computer.

## Source media sensitivity

Each project has a user-declared **Source media data sensitivity**: **No PHI
in source media**, **Source media may contain PHI**, or **Unknown — treat as
PHI** (the default). This declaration drives safeguards such as extra
confirmations before backing up to a synced folder. It doesn't determine
whether data is PHI, and it doesn't provide compliance advice.

## Verifying the claims

Local Scribe is open source under the MIT licence. Reviewers can:

- read the code, including `app/` and the offline lock in `app/main.py` and
  `app/config.py`;
- run the test suite ([Running the tests](../reference/testing.md));
- monitor network traffic with the offline lock on;
- read the [Box Sync decision record](../design-records/box-sync-decision.md)
  and the [distribution record](../design-records/distribution-feasibility.md).

## Disclaimer

Local Scribe is provided **"AS IS", without warranty of any kind**. The
authors and the UIC TRAILblazer Lab are not liable for any data loss, data
breach or other harm arising from installing, configuring or using the
software. See the [LICENSE](https://github.com/TRAILblazer-Lab-UIC/localscribe/blob/main/LICENSE).
