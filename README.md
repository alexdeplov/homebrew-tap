# Jellynote Homebrew tap

[Jellynote](https://getjellynote.app/) is a free music player for Jellyfin and Plex for macOS (Apple silicon, macOS 13+)
that analyzes tracks on your computer, marks sections on the seekbar and can auto-mix playlists (DJ Deckroom, beta).

<p>
  <img src="images/auto-dj.webp" alt="DJ Deckroom auto-mix mode in Jellynote: two decks with BPM, the next track waiting and the playing track" width="800">
</p>
<p><em>DJ Deckroom (beta): auto-mixes the playlist, one track into the next.</em></p>

<p>
  <img src="images/track-actions.webp" alt="Jellynote playlist with BPM per track and the track actions menu: Add to Playlist, Go to Artist, Track Info, Show in Finder" width="800">
</p>
<p><em>A playlist with each track's BPM, and the track actions menu.</em></p>

```sh
brew install --cask alexdeplov/tap/jellynote
```

Or in two steps: `brew tap alexdeplov/tap` then `brew install --cask jellynote`.
(If Homebrew asks you to trust the tap, run `brew trust alexdeplov/tap`.)

Homebrew installs the app as `/Applications/Jellynote.app`. It adds no `jellynote` command to Terminal:
open Jellynote like any other Mac app.

- In Finder, open **Applications** and double-click **Jellynote**.
- Or press Command-Space, type `Jellynote` and press Return.
- Or in Terminal: `open -a Jellynote`.

The first time, macOS asks whether to open an app downloaded from the internet: click **Open**
(Jellynote is signed and notarized by Apple).

Jellynote updates itself. `brew upgrade --cask jellynote` also works.
Uninstall: `brew uninstall --cask jellynote` (add `--zap` to remove settings and caches).
Linux and FreeBSD builds: https://getjellynote.app/docs/
