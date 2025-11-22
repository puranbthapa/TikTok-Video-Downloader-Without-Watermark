"""
TikTok Video Downloader - Professional Grade
Author: Senior Python Developer
Description: Downloads TikTok videos without watermark using multiple extraction methods
"""

import requests
import re
import json
import logging
from pathlib import Path
from typing import Optional, Dict, Any
from urllib.parse import urlparse, parse_qs
import time
from datetime import datetime

try:
    import yt_dlp
    YT_DLP_AVAILABLE = True
except ImportError:
    YT_DLP_AVAILABLE = False


class TikTokDownloader:
    """
    Professional TikTok video downloader with watermark removal capability.
    Implements multiple fallback methods for robust video extraction.
    """
    
    def __init__(self, output_dir: str = "downloads"):
        """
        Initialize the TikTok downloader.
        
        Args:
            output_dir: Directory to save downloaded videos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Referer': 'https://www.tiktok.com/',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'sec-ch-ua': '"Google Chrome";v="120", "Chromium";v="120", "Not-A.Brand";v="99"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"'
        })
        
        self._setup_logging()
        
    def _setup_logging(self):
        """Configure logging with file and console handlers."""
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        logging.basicConfig(
            level=logging.INFO,
            format=log_format,
            handlers=[
                logging.FileHandler('tiktok_downloader.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def extract_video_id(self, url: str) -> Optional[str]:
        """
        Extract TikTok video ID from various URL formats.
        
        Args:
            url: TikTok video URL
            
        Returns:
            Video ID or None if extraction fails
        """
        patterns = [
            r'/@[\w.-]+/video/(\d+)',
            r'/v/(\d+)',
            r'tiktok\.com/.*?(\d{19})',
            r'/video/(\d+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
                
        self.logger.warning(f"Could not extract video ID from URL: {url}")
        return None
    
    def resolve_redirect(self, url: str) -> str:
        """
        Resolve shortened TikTok URLs (vm.tiktok.com, vt.tiktok.com).
        
        Args:
            url: Potentially shortened URL
            
        Returns:
            Full resolved URL
        """
        try:
            response = self.session.head(url, allow_redirects=True, timeout=10)
            return response.url
        except Exception as e:
            self.logger.error(f"Error resolving URL: {e}")
            return url
    
    def get_video_info_api(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetch video information using TikTok's API endpoint.
        
        Args:
            video_id: TikTok video ID
            
        Returns:
            Video metadata dictionary or None
        """
        api_url = f"https://api16-normal-c-useast1a.tiktokv.com/aweme/v1/feed/?aweme_id={video_id}"
        
        try:
            response = self.session.get(api_url, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            if 'aweme_list' in data and len(data['aweme_list']) > 0:
                return data['aweme_list'][0]
                
        except Exception as e:
            self.logger.error(f"API method failed: {e}")
            
        return None
    
    def get_video_info_oembed(self, video_url: str) -> Optional[Dict[str, Any]]:
        """
        Fetch video information using TikTok's oEmbed endpoint.
        
        Args:
            video_url: Full TikTok video URL
            
        Returns:
            Video metadata or None
        """
        oembed_url = f"https://www.tiktok.com/oembed?url={video_url}"
        
        try:
            response = self.session.get(oembed_url, timeout=15)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            self.logger.error(f"oEmbed method failed: {e}")
            
        return None
    
    def extract_from_webpage(self, video_url: str) -> Optional[str]:
        """
        Extract video download URL by parsing the TikTok webpage.
        
        Args:
            video_url: Full TikTok video URL
            
        Returns:
            Direct video download URL or None
        """
        try:
            # Add cookies to appear more legitimate
            self.session.cookies.set('tt_webid', '7000000000000000000', domain='.tiktok.com')
            self.session.cookies.set('tt_webid_v2', '7000000000000000000', domain='.tiktok.com')
            
            response = self.session.get(video_url, timeout=15)
            response.raise_for_status()
            
            # Search for JSON data in the webpage with more patterns
            patterns = [
                r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__" type="application/json">(.*?)</script>',
                r'<script id="SIGI_STATE" type="application/json">(.*?)</script>',
                r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>',
            ]
            
            for pattern in patterns:
                match = re.search(pattern, response.text, re.DOTALL)
                if match:
                    try:
                        data = json.loads(match.group(1))
                        # Navigate through the JSON structure to find video URL
                        video_data = self._extract_video_from_json(data)
                        if video_data:
                            return video_data
                    except json.JSONDecodeError as e:
                        self.logger.debug(f"JSON decode error: {e}")
                        continue
                        
        except Exception as e:
            self.logger.error(f"Webpage parsing failed: {e}")
            
        return None
    
    def _extract_video_from_json(self, data: Dict) -> Optional[str]:
        """
        Navigate through JSON structure to find video download URL.
        
        Args:
            data: Parsed JSON data from webpage
            
        Returns:
            Video URL or None
        """
        try:
            # Try different possible JSON structures
            if '__DEFAULT_SCOPE__' in data:
                video_detail = data['__DEFAULT_SCOPE__'].get('webapp.video-detail', {})
                if 'itemInfo' in video_detail:
                    item_info = video_detail['itemInfo']['itemStruct']
                    if 'video' in item_info:
                        video = item_info['video']
                        # Try to get download URL without watermark
                        return video.get('downloadAddr') or video.get('playAddr')
            
            # Try __NEXT_DATA__ structure
            if 'props' in data:
                page_props = data.get('props', {}).get('pageProps', {})
                if 'itemInfo' in page_props:
                    item_struct = page_props['itemInfo'].get('itemStruct', {})
                    if 'video' in item_struct:
                        video = item_struct['video']
                        return video.get('downloadAddr') or video.get('playAddr')
                        
        except (KeyError, TypeError) as e:
            self.logger.debug(f"JSON navigation error: {e}")
            
        return None
    
    def download_via_ytdlp(self, video_url: str, output_path: Path) -> bool:
        """
        Download video using yt-dlp (most reliable method).
        
        Args:
            video_url: TikTok video URL
            output_path: Path to save the video
            
        Returns:
            True if successful, False otherwise
        """
        if not YT_DLP_AVAILABLE:
            self.logger.debug("yt-dlp not available")
            return False
            
        try:
            # Configure yt-dlp options
            ydl_opts = {
                'outtmpl': str(output_path.with_suffix('')),  # Remove .mp4 as yt-dlp adds it
                'format': 'best',
                'quiet': False,  # Show errors
                'no_warnings': False,
                'extract_flat': False,
                'nocheckcertificate': True,
                'geo_bypass': True,
                'http_headers': {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                    'Referer': 'https://www.tiktok.com/'
                }
            }
            
            self.logger.info("Downloading via yt-dlp...")
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.extract_info(video_url, download=True)
                
                # Check if file was downloaded - yt-dlp doesn't always add .mp4
                possible_files = [
                    output_path,
                    output_path.with_suffix('.mp4'),
                    output_path.with_suffix(''),  # No extension
                    Path(str(output_path.with_suffix('')) + '.mp4'),
                ]
                
                for file_path in possible_files:
                    if file_path.exists() and file_path.stat().st_size > 0:
                        # Rename to desired output with .mp4 if needed
                        if file_path != output_path:
                            if output_path.exists():
                                output_path.unlink()
                            file_path.rename(output_path)
                        self.logger.info(f"[SUCCESS] yt-dlp download successful! File size: {output_path.stat().st_size / (1024*1024):.2f} MB")
                        return True
                
                self.logger.debug(f"File not found. Checked: {[str(p) for p in possible_files]}")
                return False
                
        except Exception as e:
            self.logger.error(f"yt-dlp method failed: {str(e)}")
            return False
    
    def get_video_via_ssstik(self, video_url: str) -> Optional[str]:
        """
        Use SSSTik API to get video download URL (currently most reliable).
        
        Args:
            video_url: Full TikTok video URL
            
        Returns:
            Direct video download URL or None
        """
        try:
            api_url = "https://ssstik.io/abc?url=dl"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                'Origin': 'https://ssstik.io',
                'Referer': 'https://ssstik.io/en',
                'Accept': '*/*',
                'HX-Request': 'true',
                'HX-Current-URL': 'https://ssstik.io/en',
                'HX-Target': 'target'
            }
            
            data = {
                'id': video_url,
                'locale': 'en',
                'tt': 'RFBiZ3Bi'
            }
            
            response = self.session.post(api_url, headers=headers, data=data, timeout=15)
            
            if response.status_code == 200:
                # Parse the HTML response for download link
                # Look for the "without watermark" download button
                patterns = [
                    r'<a[^>]*href="([^"]+)"[^>]*>.*?Without watermark',
                    r'href="(https://[^"]+)"[^>]*class="[^"]*download[^"]*"',
                    r'<a[^>]*class="[^"]*download[^"]*"[^>]*href="([^"]+)"'
                ]
                
                for pattern in patterns:
                    match = re.search(pattern, response.text, re.IGNORECASE | re.DOTALL)
                    if match:
                        download_url = match.group(1)
                        # Clean up the URL
                        if download_url.startswith('//'):
                            download_url = 'https:' + download_url
                        return download_url
                        
        except Exception as e:
            self.logger.debug(f"SSSTik method failed: {e}")
            
        return None
    
    def get_video_via_snaptik(self, video_url: str) -> Optional[str]:
        """
        Use SnapTik API to get video download URL.
        
        Args:
            video_url: Full TikTok video URL
            
        Returns:
            Direct video download URL or None
        """
        try:
            api_url = "https://www.snaptik.app/abc2.php"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Origin': 'https://snaptik.app',
                'Referer': 'https://snaptik.app/'
            }
            
            data = {
                'url': video_url,
                'lang': 'en',
                'token': ''
            }
            
            response = requests.post(api_url, headers=headers, data=data, timeout=15)
            
            # Parse the response to find video URL
            video_pattern = r'href="(https://[^"]+\.mp4[^"]*)"'
            matches = re.findall(video_pattern, response.text)
            
            if matches:
                # Return the first HD quality match
                for match in matches:
                    if 'watermark' not in match.lower():
                        return match
                return matches[0]  # Return first match as fallback
                
        except Exception as e:
            self.logger.debug(f"SnapTik method failed: {e}")
            
        return None
    
    def get_video_via_tikmate(self, video_url: str) -> Optional[str]:
        """
        Use TikMate API to get video download URL.
        
        Args:
            video_url: Full TikTok video URL
            
        Returns:
            Direct video download URL or None
        """
        try:
            api_url = "https://tikmate.app/download"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Origin': 'https://tikmate.app',
                'Referer': 'https://tikmate.app/'
            }
            
            data = {'url': video_url}
            
            response = requests.post(api_url, headers=headers, data=data, timeout=15)
            
            # Parse response for download link
            if 'downloadURL' in response.text:
                match = re.search(r'"downloadURL":"([^"]+)"', response.text)
                if match:
                    return match.group(1).replace('\\/', '/')
                    
        except Exception as e:
            self.logger.debug(f"TikMate method failed: {e}")
            
        return None

    def download_video(self, url: str, filename: Optional[str] = None) -> bool:
        """
        Main method to download TikTok video without watermark.
        
        Args:
            url: TikTok video URL
            filename: Optional custom filename
            
        Returns:
            True if download successful, False otherwise
        """
        self.logger.info(f"Starting download for: {url}")
        
        # Resolve shortened URLs
        if 'vm.tiktok.com' in url or 'vt.tiktok.com' in url:
            url = self.resolve_redirect(url)
            self.logger.info(f"Resolved URL: {url}")
        
        # Extract video ID
        video_id = self.extract_video_id(url)
        if not video_id:
            self.logger.error("Failed to extract video ID")
            return False
        
        self.logger.info(f"Video ID: {video_id}")
        
        # Generate filename first
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tiktok_{video_id}_{timestamp}.mp4"
        
        if not filename.endswith('.mp4'):
            filename += '.mp4'
        
        output_path = self.output_dir / filename
        
        # Method 1: Try yt-dlp first (most reliable)
        self.logger.info("Method 1: Trying yt-dlp...")
        if self.download_via_ytdlp(url, output_path):
            return True
        
        # Continue with API methods if yt-dlp fails
        download_url = None
        
        # Method 2: SSSTik API (currently very reliable)
        self.logger.info("Method 2: Trying SSSTik API...")
        download_url = self.get_video_via_ssstik(url)
        
        # Method 3: SnapTik API
        if not download_url:
            self.logger.info("Method 3: Trying SnapTik API...")
            download_url = self.get_video_via_snaptik(url)
        
        # Method 4: TikMate API
        if not download_url:
            self.logger.info("Method 4: Trying TikMate API...")
            download_url = self.get_video_via_tikmate(url)
        
        # Method 5: Direct API endpoint
        if not download_url:
            self.logger.info("Method 5: Trying TikTok API...")
            video_info = self.get_video_info_api(video_id)
            if video_info and 'video' in video_info:
                download_url = video_info['video'].get('downloadAddr')
                if not download_url:
                    download_url = video_info['video'].get('playAddr')
        
        # Method 6: Webpage parsing
        if not download_url:
            self.logger.info("Method 6: Trying webpage parsing method...")
            download_url = self.extract_from_webpage(url)
        
        if not download_url:
            self.logger.error("Failed to extract download URL using all available methods")
            if not YT_DLP_AVAILABLE:
                self.logger.info("\n💡 Tip: Install yt-dlp for better reliability:")
                self.logger.info("  pip install yt-dlp")
            return False
        
        # Download the video
        try:
            self.logger.info(f"Downloading video to: {output_path}")
            response = self.session.get(download_url, stream=True, timeout=30)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            print(f"\rProgress: {progress:.1f}%", end='', flush=True)
            
            print()  # New line after progress
            self.logger.info(f"Download completed: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Download failed: {e}")
            if output_path.exists():
                output_path.unlink()  # Clean up partial download
            return False
    
    def download_multiple(self, urls: list, delay: float = 2.0) -> Dict[str, bool]:
        """
        Download multiple TikTok videos.
        
        Args:
            urls: List of TikTok video URLs
            delay: Delay between downloads in seconds
            
        Returns:
            Dictionary mapping URLs to success status
        """
        results = {}
        
        for i, url in enumerate(urls, 1):
            self.logger.info(f"\nDownloading {i}/{len(urls)}")
            results[url] = self.download_video(url)
            
            if i < len(urls):
                time.sleep(delay)  # Rate limiting
        
        return results


def main():
    """Main execution function with example usage."""
    print("=" * 60)
    print("TikTok Video Downloader - Professional Edition")
    print("=" * 60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    # Example: Single video download
    video_url = input("\nEnter TikTok video URL: ").strip()
    
    if video_url:
        success = downloader.download_video(video_url)
        
        if success:
            print("\n[SUCCESS] Video downloaded successfully!")
        else:
            print("\n[FAILED] Download failed. Check the log file for details.")
    else:
        print("No URL provided.")


if __name__ == "__main__":
    main()
