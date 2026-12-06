# Activity and diagnostics

**Activity & Diagnostics** in the top bar shows what Local Scribe has done
that affects privacy or data safety. It also produces a sanitised diagnostics
file when you need help.

![Activity & Diagnostics](../assets/screenshots/activity/01-activity.png){ .shot }

## Cards

- **Offline Lock**: **On** or **Off**, with a **Manage privacy settings**
  link.
- **Backup folders**: how many projects have a backup folder set.
- **Last online action**: the most recent network-affecting action, such as a
  model download, update check or backup.
- **Activity history**: the latest 200 events, filterable by **All**,
  **Online** or **Data safety**. A Box Sync backup appears under both. Tick
  **Show technical details** for more. Events never contain transcript
  content.

## Storage locations

Open **Storage locations** to see exactly where projects, models, logs and
settings are stored on this computer.

## Troubleshooting: diagnostics you can inspect

1. Open **Troubleshooting** and click **Generate preview**.
2. Read the preview. It contains runtime and settings status only, with **no
   media, transcript content, tokens or user paths**.
3. Tick **I inspected this preview and want to save it to my computer.**
4. Click **Save diagnostics JSON**. The file is `localscribe-diagnostics.json`.

![A diagnostics preview, ready to inspect](../assets/screenshots/activity/02-diagnostics.png){ .shot }

Nothing is sent anywhere. Attach the file to a GitHub issue only if you choose
to.

## Local health checks

**Settings > Application > Local health checks** checks free storage,
data-folder access, the selected model's files and the Python runtime. Click
**Re-check** after fixing something. These checks only look at your own
computer and make no network requests.

![Local health checks in Settings](../assets/screenshots/settings/06-health-checks.png){ .shot }
