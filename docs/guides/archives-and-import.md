# Project archives and import

A project archive (`.lsproj`) is a single file containing a whole project:
transcripts, edit history, speakers, review state, metadata and, optionally,
the source media. Every file inside has a **SHA-256 checksum**, verified on
import. Use archives to move a project to another computer, keep an offline
backup, or hand a whole study to a colleague.

## Export a project

1. Open the project.
2. Click **Export project** in the header.
3. The archive builds and downloads as
   `<project-slug>-YYYYMMDD-HHMMSS.lsproj`. The project-page button includes
   source media.

Transient caches and logs are always left out.

!!! warning "Treat archives like the data they contain"
    An archive is not encrypted. Store and transfer it only in places
    approved for your data, such as an encrypted drive or an approved
    institutional service.

## Import a project

1. Click **Projects** in the top bar, then **Import project**.
2. Choose a `.lsproj` (or a `.zip` from an older version).
3. If a project with the same name already exists, you choose:
   - **OK** to replace it. You'll then be asked whether to create a recovery
     snapshot of the existing project first (recommended).
   - **Cancel** to keep both, importing a renamed copy.
4. When the import finishes you'll see *"Imported "…". Archive integrity
   verified."*

![Projects page with the Import project button](../assets/screenshots/projects/04-projects-list.png){ .shot }

- **Older archives** without checksums still import, with a warning that
  their integrity couldn't be verified.
- **Transcript-only archives** (exported without media) import with their
  transcripts available. The recordings show **Source media missing** until
  the media is added again.

## Try it with the demo project

The repository includes `demo/LocalScribe-Demo.lsproj`, the fully reviewed
synthetic project used in these docs. Import it to explore every feature
without transcribing anything.

## Format

The archive layout, manifest, provenance and migration rules are specified in
[.lsproj format](../reference/lsproj-format.md).

**Next:** [Recovery snapshots](recovery-snapshots.md)
