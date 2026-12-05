# Jellynote Homebrew tap

[Jellynote](https://getjellynote.app/) is a free Jellyfin music player for macOS (Apple silicon, macOS 13+)
that analyzes tracks on your computer, marks sections on the seekbar and can auto-mix playlists (DJ Deckroom, beta).

```sh
brew install --cask alexdeplov/tap/jellynote
```

Or in two steps: `brew tap alexdeplov/tap` then `brew install --cask jellynote`.
(If Homebrew asks you to trust the tap, run `brew trust alexdeplov/tap`.)

Jellynote updates itself. `brew upgrade --cask jellynote` also works.
Uninstall: `brew uninstall --cask jellynote` (add `--zap` to remove settings and caches).
Linux and FreeBSD builds: https://getjellynote.app/docs/
