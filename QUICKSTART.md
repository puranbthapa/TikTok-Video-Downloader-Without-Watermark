# 🚀 Quick Start Guide

## ✅ Your Downloader is Ready!

Both test videos downloaded successfully:
- ✅ Video 1: 8.55 MB (1080p)
- ✅ Video 2: 0.49 MB (720p)

## 🎯 How to Use

### Method 1: Double-Click Launchers (Recommended)

**Windows Batch Files:**
- `start_gui.bat` - Launch GUI interface
- `start_cli.bat` - Launch CLI interface

**PowerShell:**
- `start_gui.ps1` - Launch GUI (PowerShell version)

### Method 2: Command Line

**Always use the virtual environment:**

```powershell
# GUI Interface
.\.venv\Scripts\python.exe gui_downloader.py

# CLI Interface
.\.venv\Scripts\python.exe tiktok_downloader.py

# Quick batch script
.\.venv\Scripts\python.exe quick_download.py
```

## ⚠️ Important: Use Virtual Environment

**DON'T do this:**
```powershell
python gui_downloader.py  # ❌ Uses system Python (missing yt-dlp)
```

**DO this:**
```powershell
.\start_gui.bat           # ✅ Uses virtual environment
# OR
.\.venv\Scripts\python.exe gui_downloader.py  # ✅ Explicit path
```

## 🔧 Why This Matters

The system Python doesn't have `yt-dlp` installed. The virtual environment (`.venv`) does.

**What happens if you use wrong Python:**
- ❌ Method 1 (yt-dlp): FAILS - "yt-dlp not available"
- ⏳ Method 2-6: Try other methods (slower, less reliable)
- ❌ Result: Download may fail

**With correct Python (.venv):**
- ✅ Method 1 (yt-dlp): SUCCESS - Fast and reliable
- 🎉 Result: Downloads work perfectly

## 📋 Usage Examples

### GUI Interface (Easiest)

1. Double-click `start_gui.bat`
2. Paste TikTok URL
3. Click "Download Single"
4. Done! ✅

### CLI Interface (For Terminal Users)

1. Run: `.\.venv\Scripts\python.exe tiktok_downloader.py`
2. Paste URL when prompted
3. Press Enter
4. Done! ✅

### Batch Download (Multiple Videos)

**Option A: GUI**
1. Launch GUI
2. Paste multiple URLs in the text area (one per line)
3. Click "Download Multiple"

**Option B: Edit Script**
1. Open `quick_download.py`
2. Add your URLs to the list
3. Run: `.\.venv\Scripts\python.exe quick_download.py`

## 📁 Where Are My Videos?

All videos are saved to: `downloads\`

Filename format:
```
tiktok_[VIDEO_ID]_[TIMESTAMP].mp4
```

Example:
```
downloads\tiktok_7569814683876609298_20251122_152035.mp4
```

## 🎬 Currently Downloaded Videos

1. `tiktok_7574114881423543582_20251122_145600.mp4` - 8.55 MB
2. `tiktok_7569814683876609298_20251122_152035.mp4` - 0.49 MB

## 💡 Pro Tips

1. **Always use the launchers** (`start_gui.bat` or `start_cli.bat`)
2. **Clipboard shortcut**: Copy URL, click "Paste" in GUI
3. **Batch processing**: Add multiple URLs, one per line
4. **Check logs**: See `tiktok_downloader.log` for details
5. **Custom location**: Use "Browse" in GUI to change save folder

## 🐛 Troubleshooting

### "Failed to download" in GUI

**Cause:** Ran with wrong Python (system Python without yt-dlp)

**Solution:**
```powershell
# Use the launcher scripts
.\start_gui.bat

# Or use explicit path
.\.venv\Scripts\python.exe gui_downloader.py
```

### "yt-dlp not available"

**Solution:**
```powershell
# Install in virtual environment
.\.venv\Scripts\pip.exe install yt-dlp
```

### GUI won't start

**Check:**
1. Virtual environment exists: `.venv\Scripts\python.exe`
2. Dependencies installed: `.venv\Scripts\pip.exe list`
3. Run: `.venv\Scripts\pip.exe install -r requirements.txt`

## 📦 Project Structure

```
tiktok/
├── start_gui.bat           ⭐ Double-click to launch GUI
├── start_cli.bat           ⭐ Double-click for CLI
├── start_gui.ps1           PowerShell launcher
├── tiktok_downloader.py    Core engine
├── gui_downloader.py       GUI application
├── quick_download.py       Batch script
├── test_url.py            URL tester
├── requirements.txt        Dependencies
├── downloads/             Your videos
│   ├── tiktok_*_*.mp4
│   └── ...
└── .venv/                 Virtual environment
    └── Scripts/
        └── python.exe     ⭐ Use this Python
```

## ✨ Features Working

- ✅ Download without watermark
- ✅ Multiple URL formats supported
- ✅ Batch download
- ✅ Progress tracking
- ✅ Error handling
- ✅ Logging
- ✅ GUI & CLI interfaces
- ✅ High quality (up to 1080p)

## 🎉 You're All Set!

Just double-click `start_gui.bat` and start downloading! 🚀

---

**Need help?** Check `tiktok_downloader.log` for detailed error messages.
