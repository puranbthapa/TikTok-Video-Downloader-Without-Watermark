# TikTok Video Downloader Without Watermark

A professional-grade TikTok video downloader built with Python that removes watermarks and provides both CLI and GUI interfaces.

## Features

- ✅ Download TikTok videos without watermark
- ✅ Support for multiple URL formats (including shortened URLs)
- ✅ Batch download multiple videos
- ✅ Professional GUI interface with progress tracking
- ✅ Comprehensive error handling and logging
- ✅ Rate limiting to prevent API abuse
- ✅ Multiple extraction methods for reliability
- ✅ Cross-platform compatibility (Windows, macOS, Linux)

## Requirements

- Python 3.7+
- requests library

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface (CLI)

Run the main script:
```bash
python tiktok_downloader.py
```

Enter a TikTok video URL when prompted.

### Graphical User Interface (GUI)

Launch the GUI application:
```bash
python gui_downloader.py
```

Features:
- Paste URLs directly from clipboard
- Download single or multiple videos
- Choose custom output directory
- Real-time download progress and logging
- Clean, professional interface

### Programmatic Usage

```python
from tiktok_downloader import TikTokDownloader

# Initialize downloader
downloader = TikTokDownloader(output_dir="my_videos")

# Download single video
success = downloader.download_video("https://www.tiktok.com/@user/video/1234567890")

# Download multiple videos
urls = [
    "https://www.tiktok.com/@user/video/1234567890",
    "https://www.tiktok.com/@user/video/0987654321"
]
results = downloader.download_multiple(urls, delay=2.0)
```

## Architecture

### Core Components

1. **TikTokDownloader Class**
   - Main download engine
   - Multiple extraction methods (API, webpage parsing, oEmbed)
   - Automatic fallback mechanisms
   - Session management with proper headers

2. **Video Extraction Methods**
   - API endpoint extraction
   - Webpage HTML parsing with JSON extraction
   - oEmbed metadata retrieval
   - Automatic URL resolution for shortened links

3. **Error Handling**
   - Comprehensive exception handling
   - Detailed logging to file and console
   - Graceful degradation when methods fail
   - Partial download cleanup

4. **GUI Interface**
   - Thread-safe operations
   - Real-time logging display
   - Progress indication
   - Batch processing support

## Technical Details

### URL Resolution
The downloader handles various TikTok URL formats:
- Standard: `https://www.tiktok.com/@username/video/1234567890`
- Mobile: `https://vm.tiktok.com/xxxxx`
- Shortened: `https://vt.tiktok.com/xxxxx`

### Watermark Removal
The application prioritizes download URLs that don't contain watermarks by:
1. Accessing TikTok's API endpoints directly
2. Extracting download URLs from webpage metadata
3. Using multiple fallback methods for reliability

### Rate Limiting
Built-in delays between requests prevent API rate limiting:
- 2-second default delay between downloads
- Configurable in batch operations
- Respectful of TikTok's servers

## Logging

All operations are logged to:
- Console output (INFO level)
- `tiktok_downloader.log` file (detailed logging)

Log format:
```
2025-11-22 10:30:45 - __main__ - INFO - Starting download for: https://...
```

## Error Handling

The application handles:
- Invalid URLs
- Network timeouts
- API failures
- Parsing errors
- File system issues
- Partial downloads (automatic cleanup)

## Best Practices

1. **Respect Rate Limits**: Don't download too many videos too quickly
2. **Check Logs**: Review logs for debugging failed downloads
3. **Network Stability**: Ensure stable internet connection for best results
4. **Legal Compliance**: Only download videos you have rights to download
5. **Storage**: Ensure sufficient disk space for video downloads

## Troubleshooting

### Download Fails
- Check internet connection
- Verify URL is valid and video is public
- Check logs for detailed error messages
- Try again after a few minutes (rate limiting)

### No Video Found
- Ensure video is public, not private
- Try copying the URL again from TikTok app
- Some videos may be region-restricted

### Import Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version (3.7+)

## Project Structure

```
tiktok/
├── tiktok_downloader.py    # Core downloader engine (CLI)
├── gui_downloader.py        # GUI application
├── requirements.txt         # Python dependencies
├── README.md               # Documentation
├── downloads/              # Default output directory (created automatically)
└── tiktok_downloader.log   # Log file (created automatically)
```

## Advanced Features

### Custom Output Directory
```python
downloader = TikTokDownloader(output_dir="custom/path")
```

### Custom Filename
```python
downloader.download_video(url, filename="my_video.mp4")
```

### Batch Processing with Custom Delay
```python
results = downloader.download_multiple(urls, delay=5.0)  # 5 second delay
```

## Performance Considerations

- Downloads are I/O bound, not CPU bound
- Network speed is the primary bottleneck
- Memory usage is minimal (streaming download)
- Concurrent downloads possible with threading (GUI uses this)

## Security

- No credentials required
- No user data collected
- All requests use HTTPS
- Session management for security
- No external API keys needed

## Future Enhancements

Potential improvements:
- Parallel downloads with thread pool
- Download queue management
- Video quality selection
- Metadata extraction (likes, comments, etc.)
- Playlist/profile download support
- Resume interrupted downloads
- Format conversion options

## License

This project is for educational purposes. Ensure you comply with TikTok's Terms of Service and local laws regarding content downloading.

## Disclaimer

This tool is provided as-is for educational purposes. Users are responsible for ensuring their use complies with TikTok's Terms of Service and applicable laws. The developers assume no liability for misuse of this software.

## Support

For issues or questions:
1. Check the log file for detailed error messages
2. Ensure you're using the latest version
3. Verify all dependencies are correctly installed
4. Review the troubleshooting section

## Version History

- v1.0.0 (2025-11-22)
  - Initial release
  - CLI and GUI interfaces
  - Multiple extraction methods
  - Batch download support
  - Comprehensive error handling
