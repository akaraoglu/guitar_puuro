# Guitar Puuro

Guitar Puuro is a browser-based guitar practice player. It opens with an original eight-bar exercise with clean lead, distorted rhythm, and drums. You can slow it down, loop a section, switch between tab and standard notation, and mute or solo tracks.

[Play online](https://akaraoglu.github.io/guitar_puuro/) · [Download offline](https://github.com/akaraoglu/guitar_puuro/releases/latest/download/guitar-puuro.html)

## Play online or offline

The hosted player and the offline download use the same standalone HTML file, including the demo and sounds. To practice without internet access, save `guitar-puuro.html` and open it directly in your browser.

Tap or click **Play** when the sounds finish loading. Open **Library** to browse songs or import your own tabs.

- **Open folder** adds `.gp`, `.gpx`, `.gp5`, `.gp4`, and `.gp3` tabs from the selected folder and its subfolders. Click a song in the sidebar to open it. Choosing another folder replaces the library for that session.
- **Add Song** accepts the same tab formats and works on devices that only offer a file picker. You can add several tabs at once or open a single tab directly. The imported library resets when you reload the page.
- Click the library search icon or press **Ctrl+F** (**⌘+F** on Mac) to search by text or filter by tuning. Press **Esc** in the library to close search and show all songs.
- **Instruments** has master volume and a track mixer. Choose **Practice mix** to bring the displayed track forward, or **Song mix** to hear the tab’s balance. Track volume, mute, and solo work in both modes.
- **Instruments → Load SoundFont** opens an `.sf2` or `.sf3` file. **Use default sounds** restores Puuro's sampled clean, overdriven, and distorted guitars plus fingered and picked bass. Drums and other instruments use MuseScore General Lite. Reloading starts with the default sounds.
- The app reads local tabs and SoundFonts in your browser. It stores player preferences on your device.

### Studio controls

Open **Appearance** using the theme name in the top right or the steaming bowl on a phone. The player starts in **Vintage** dark. Choose Vintage, Metal, Grunge, Rock or Pop and switch between light and dark. The finish changes the colors, wood, hardware and inlays while your sound stays the same. The browser remembers your choice when local storage is available.

- Select **Focus** or press **F** to give the fretboard and score more room. The beat counter follows the current bar. Use **Exit focus**, **F** or **Esc** to return to your layout and keep your loop. The library icon opens the song list directly from Focus.
- Turn on **Follow** to scroll the score and keep active frets in view. Turn it off to explore the neck manually.
- Switch the fretboard between **Frets**, **Notes** and **Fingers**. In Fingers view, 1–4 run from index to pinky, T means thumb, 0 means open string and a dash means the finger is unknown. **Suggested** means the player inferred at least one fingering.
- Play the filled markers and look ahead to the outlines. A moving light traces a change of position for the same finger. Side bars mean keep the finger down. Pause to read the next move. S2 means string 2.
- When paused, use **Previous note** and **Next note** beneath the fretboard, or press **,** and **.**, to step through notes and chords. If a loop is active, stepping stops at its boundaries.
- Tap the speed percentage to pick a preset, drag the slider or enter a value from 25% to 125%. The − and + buttons change speed by five percentage points. The BPM display follows tempo changes in the score.
- Select **Loop** to repeat the current section or the whole song if there are no sections. Select it again to clear the loop.
- Open **Playback options** beside the speed control to set the count-in or metronome.
- Open **Song files** for GP and MIDI downloads and any lesson or backing track links.

### Add song names and YouTube links

Put a plain-text `songlist.json` at the top of your song folder. Use the exact path relative to that folder as each key, with `/` between directories. The entries appear in the order you write them. Any other tabs appear alphabetically by path and use their filenames as titles. With **Add Song**, you can select the manifest alongside its tabs and use filenames as keys.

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

1. Replace the local preview note in **Licenses and source** in `app.html` with a link to the matching tagged release and remove the preview label from this README.
2. Build and test `guitar-puuro.html` from the tagged source.
3. Attach only `guitar-puuro.html` to the draft release before publishing. Verify that GitHub’s automatic source archive builds the same file.
4. Publish the stable release and check **Actions → Publish player to GitHub Pages**. The workflow verifies the download against GitHub’s SHA-256 digest and publishes it as `index.html`. Branch pushes, drafts and prereleases leave the site unchanged.

To deploy an existing stable release or roll back the site, choose **Actions → Publish player to GitHub Pages → Run workflow** on `main` and enter the release tag, such as `v1.0.0`. This changes only the hosted version. The offline link follows GitHub’s latest release.

## License

The Guitar Puuro application code, build script, and original Puuro Warm-up exercise in both alphaTex and Guitar Pro formats are licensed under the [GNU General Public License version 3 only](LICENSE) (`GPL-3.0-only`). The editable exercise is in `demo/puuro-warm-up.alphatex`.

Bundled third-party components retain their own licenses. See the [third-party notices](THIRD_PARTY_NOTICES.md) for credits, terms, and source locations.
