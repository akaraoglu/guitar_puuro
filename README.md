# Guitar Puuro

Guitar Puuro is a browser-based guitar practice player. It opens with an original eight-bar exercise with clean lead, distorted rhythm, and drums. You can slow it down, loop a section, switch between tab and standard notation, and mute or solo tracks.

## Run locally

If you downloaded `guitar-puuro.html`, open it directly in your browser. The single file includes the player, demo, and sounds. You can move it to another folder or device and open it offline.

If you cloned the repository or extracted `guitar-puuro-source.zip`, run `python3 build.py` in the project folder first. Then open the generated `guitar-puuro.html`.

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

## Prepare a release

1. From the release commit, run `git archive --format=zip --prefix=guitar-puuro/ -o guitar-puuro-source.zip HEAD`.
2. Extract the archive into an empty directory and run `python3 build.py` inside the extracted `guitar-puuro/` folder. The build uses the Python standard library and the assets in the archive.
3. Offer the resulting `guitar-puuro.html` and its matching `guitar-puuro-source.zip` together on the same release page.

## License

The Guitar Puuro application code, build script, and original Puuro Warm-up exercise in both alphaTex and Guitar Pro formats are licensed under the [GNU General Public License version 3 only](LICENSE) (`GPL-3.0-only`). The editable exercise is in `demo/puuro-warm-up.alphatex`.

Bundled third-party components retain their own licenses. See the [third-party notices](THIRD_PARTY_NOTICES.md) for credits, terms, and source locations.
