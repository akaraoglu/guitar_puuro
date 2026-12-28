# Guitar Puuro

Guitar Puuro is a browser-based guitar practice player. It opens with an original eight-bar exercise with clean lead, distorted rhythm, and drums. You can slow it down, loop a section, switch between tab and standard notation, and mute or solo tracks.

[Play online](https://akaraoglu.github.io/guitar_puuro/) · [Download offline](https://github.com/akaraoglu/guitar_puuro/releases/latest/download/guitar-puuro.html)

## Play online or offline

The hosted player and the offline download use the same standalone HTML file. The first load is about 53 MiB because the demo and sounds are included. To practice without internet access, save `guitar-puuro.html` and open it directly in your browser.

Tap or click **Play** when the sounds finish loading.

- **Open song folder** adds `.gp`, `.gpx`, `.gp5`, `.gp4`, and `.gp3` tabs from the selected folder and its subfolders. Click a song in the sidebar to open it. Choosing another folder replaces the library for that session.
- **Add files** accepts the same tab formats and works on devices that only offer a file picker. You can add several tabs at once or open a single tab directly. The imported library resets when you reload the page.
- **Instruments → Load SoundFont** opens an `.sf2` or `.sf3` file. **Use default sounds** restores MuseScore General Lite. Reloading starts with the default sounds.
- The app reads local tabs and SoundFonts in your browser. It stores player preferences on your device.

### Add song names and YouTube links

Put a plain-text `songlist.json` at the top of your song folder. Use the exact path relative to that folder as each key, with `/` between directories. The entries appear in the order you write them. Any other tabs appear alphabetically by path and use their filenames as titles. With **Add files**, you can select the manifest alongside its tabs and use filenames as keys.

```json
{
  "Rock/My Song.gp5": {
    "title": "My Song",
    "artist": "My Band",
    "tuning": "Drop D",
    "tempo": 120
  }
}
```

All fields are optional. Add a `lesson` or `backingTrack` string with an HTTPS YouTube video URL to show a link for that tab. The videos open in a new browser tab when you click a link and require internet access. Keep personal tabs and their manifest in `tabs/` for a local checkout. Git ignores that folder, and the HTML build includes the original demo.

## Build from source

Open the [GitHub release](https://github.com/akaraoglu/guitar_puuro/releases) for your version and download **Source code (zip)** or **Source code (tar.gz)** under **Assets**. Extract the archive and run `python3 build.py` in the folder containing `app.html`. The build uses the Python standard library and bundled assets to produce `guitar-puuro.html`.

## Prepare a release

1. Update the release link in the **Licenses and source** section of `app.html` to match the new tag.
2. Build and test `guitar-puuro.html` from the tagged source.
3. Attach only `guitar-puuro.html` to the draft release before publishing. Verify that GitHub’s automatic source archive builds the same file.
4. Publish the stable release and check **Actions → Publish player to GitHub Pages**. The workflow verifies the download against GitHub’s SHA-256 digest and publishes it as `index.html`. Branch pushes, drafts and prereleases leave the site unchanged.

To deploy an existing stable release or roll back the site, choose **Actions → Publish player to GitHub Pages → Run workflow** on `main` and enter the release tag, such as `v1.0.0`. This changes only the hosted version. The offline link follows GitHub’s latest release.

## License

The Guitar Puuro application code, build script, and original Puuro Warm-up exercise in both alphaTex and Guitar Pro formats are licensed under the [GNU General Public License version 3 only](LICENSE) (`GPL-3.0-only`). The editable exercise is in `demo/puuro-warm-up.alphatex`.

Bundled third-party components retain their own licenses. See the [third-party notices](THIRD_PARTY_NOTICES.md) for credits, terms, and source locations.
