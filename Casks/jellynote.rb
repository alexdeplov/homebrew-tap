cask "jellynote" do
  # --- bumped automatically by scripts/bump.py (do not hand-edit these two lines in releases) ---
  version "0.1.47"
  sha256 "620f7df89de2a619ea0eeb579ba283a44aa1b88d48b4d27e5e0e7642788572a0"

  # IMPORTANT: use the VERSIONED zip. https://getjellynote.app/releases/Jellynote.zip is a moving
  # "latest" alias, so a pinned sha256 would break on every release.
  url "https://getjellynote.app/releases/Jellynote-#{version}.zip"
  name "Jellynote"
  desc "Music player for Jellyfin and Plex with track analysis and DJ auto-mix"
  homepage "https://getjellynote.app/"

  # Sparkle feed, also the app's own SUFeedURL (Info.plist). Newest item is first in the feed.
  livecheck do
    url "https://getjellynote.app/releases/appcast.xml"
    strategy :sparkle, &:short_version
  end

  # The app updates itself through Sparkle (SUAutomaticallyUpdate = true), so `brew upgrade`
  # must not fight it.
  auto_updates true
  # LSMinimumSystemVersion is 13.0 (= Ventura). The binary is arm64 only (no x86_64 slice).
  depends_on arch: :arm64
  depends_on macos: :ventura

  app "Jellynote.app"

  # ASSUMPTION TO VERIFY: Claude must replace these with the paths the app really writes
  # (bundle id is com.pleeq.jellynote.rust; check the Rust code for the config/cache/db dirs).
  # `zap` is optional in a personal tap; delete the stanza if you cannot verify the paths.
  zap trash: [
    "~/Library/Application Support/com.pleeq.jellynote.rust",
    "~/Library/Application Support/Jellynote",
    "~/Library/Caches/com.pleeq.jellynote.rust",
    "~/Library/Preferences/com.pleeq.jellynote.rust.plist",
    "~/Library/Saved Application State/com.pleeq.jellynote.rust.savedState",
  ]
end
