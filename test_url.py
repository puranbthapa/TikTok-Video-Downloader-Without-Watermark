"""Quick test for specific URL"""
from tiktok_downloader import TikTokDownloader

url = "https://www.tiktok.com/@technolozics/video/7569814683876609298"
print(f"Testing URL: {url}\n")

downloader = TikTokDownloader(output_dir="downloads")
success = downloader.download_video(url)

print(f"\n{'='*60}")
if success:
    print("SUCCESS! Video downloaded.")
else:
    print("FAILED! Could not download video.")
print('='*60)
