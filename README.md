# Aktar for Alfred

Upload the clipboard or files to **your own** S3, Cloudflare R2, Backblaze B2, DigitalOcean Spaces or MinIO bucket from [Alfred](https://www.alfredapp.com), and find any link you uploaded before. It works through the [Aktar](https://getaktar.com) app and its `aktar` command, so your storage keys stay in Aktar.

## What it does

- **`aktar`** shows **Upload Clipboard** first: the file, image or text on the clipboard goes to your bucket and the link is copied.
- **`aktar <words>`** searches your recent uploads. Enter copies the link (the short link if there is one), ⌘Enter opens it, ⌘Y previews it.
- **Upload with Aktar** in Alfred's file actions uploads the selected files and copies their links.
- A **hotkey** (none set by default) uploads the files selected in Finder.

## Setup

1. Install [Aktar for Mac](https://getaktar.com) (0.18 or later) and add a destination.
2. In Aktar, open **Settings › Integrations**, turn on **Allow local connections** and copy the token.
3. Install the command and connect it: `brew install getaktar/tap/aktar-cli` (or `npm install -g @getaktar/cli`), then `aktar login`.
4. Open `Aktar.alfredworkflow`. In the workflow's **Configure Workflow** you can change the keyword or point it at the `aktar` command if it isn't in `/opt/homebrew/bin`, `/usr/local/bin` or your PATH.

Workflows need Alfred's Powerpack.

## Privacy

The workflow only runs the `aktar` command, which talks to the Aktar app on this Mac (127.0.0.1). It sends nothing anywhere else, has no analytics and doesn't update itself.

## Development

`python3 build.py` writes `info.plist` and `dist/Aktar.alfredworkflow`. The scripts are in `src/`: `history.js` is the Script Filter, `upload.sh` uploads, copies the links and returns the notification text, `aktar-path.sh` finds the command.
