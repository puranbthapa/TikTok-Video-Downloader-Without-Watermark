"""
Quick Download Script - Simple interface for TikTok downloads
"""

from tiktok_downloader import TikTokDownloader


def main():
    """Quick download with minimal setup."""
    print("=" * 60)
    print("TikTok Quick Downloader")
    print("=" * 60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    # Example URLs - replace with your own
    urls = [
        "https://www.tiktok.com/@rpn/video/7574114881423543582",
        # Add more URLs here
    ]
    
    print(f"\nDownloading {len(urls)} video(s)...\n")
    
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Processing: {url}")
        success = downloader.download_video(url)
        
        if success:
            print(f"    [SUCCESS] Downloaded!")
        else:
            print(f"    [FAILED] Could not download")
    
    print("\n" + "=" * 60)
    print("Download complete! Check the 'downloads' folder.")
    print("=" * 60)


if __name__ == "__main__":
    main()
