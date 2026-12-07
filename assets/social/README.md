# Social sharing cards

Branded preview images for sharing Local Scribe. All five are made by
`make_social_cards.py` from the real logo, the Space Grotesk wordmark, the brand palette and a
screenshot of the editor. Rerun it after changing the brand or the screenshot:

```bash
pip install playwright pillow && python -m playwright install chromium
python assets/social/make_social_cards.py
```

| File | Size | Use it for |
|---|---|---|
| `social-preview.png` | 1280×640 | **GitHub**: repo **Settings → General → Social preview → Edit → Upload an image** (under 1 MB) |
| `cards/og-1200x630.png` | 1200×630 | Link previews (Open Graph): LinkedIn, Facebook, Slack, Discord, Teams, Bluesky, Mastodon, iMessage |
| `cards/x-1200x675.png` | 1200×675 | X / Twitter posts and `summary_large_image` cards |
| `cards/square-1080x1080.png` | 1080×1080 | Feed posts on Instagram, LinkedIn and Facebook |
| `cards/story-1080x1920.png` | 1080×1920 | Instagram, Facebook and LinkedIn stories |

Key text sits inside the centre of each wide card, so it survives the slight crops some
networks apply.

## Alt text

> Local Scribe logo, a mint padlock containing a sound waveform, beside the words "Local
> Scribe: private, offline AI transcription and transcript review for researchers." Tags read
> 100% offline, free and open source, about 100 languages, Windows, macOS and Linux. A
> screenshot shows the transcript editor with a waveform and colour-coded speakers. A UIC
> TRAILblazer Lab project, github.com/TRAILblazer-Lab-UIC/localscribe.

## Ready-to-post copy

**LinkedIn / Facebook**
> Transcribing interviews shouldn't mean uploading participants' voices to someone else's
> cloud. Local Scribe is a free, open-source app from the UIC TRAILblazer Lab that runs
> OpenAI's Whisper entirely on your own computer: fast AI first drafts in about 100
> languages, then a review workbench for humans to check every word, tag speakers,
> de-identify and export. No accounts, no uploads, with an offline lock.
> Windows · macOS · Linux → https://github.com/TRAILblazer-Lab-UIC/localscribe
> #QualitativeResearch #OpenScience #DataPrivacy #IRB

**X / Bluesky / Mastodon** (under 280 characters)
> Local Scribe: free, open-source AI transcription that never leaves your computer. Whisper on
> your own GPU, then click-to-hear review, speaker tags and de-identification. Built for
> human-subjects research by the UIC TRAILblazer Lab.
> https://github.com/TRAILblazer-Lab-UIC/localscribe

## Web page meta tags

For a project website, these tags make links unfurl with the card. The docs site gets them
automatically through `overrides/main.html`.

```html
<meta property="og:title" content="Local Scribe: private, offline AI transcription for research">
<meta property="og:description" content="Free, open-source transcription, translation and transcript review that runs entirely on your own computer. A UIC TRAILblazer Lab project.">
<meta property="og:image" content="https://raw.githubusercontent.com/TRAILblazer-Lab-UIC/localscribe/main/assets/social/cards/og-1200x630.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Local Scribe logo and tagline beside a screenshot of the transcript editor">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://raw.githubusercontent.com/TRAILblazer-Lab-UIC/localscribe/main/assets/social/cards/x-1200x675.png">
```
