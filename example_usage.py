"""
Example usage of the TikTok Downloader
Demonstrates various use cases and features
"""

from tiktok_downloader import TikTokDownloader
from pathlib import Path


def example_single_download():
    """Example: Download a single TikTok video."""
    print("\n" + "="*60)
    print("Example 1: Single Video Download")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    # Replace with actual TikTok URL
    url = "https://www.tiktok.com/@user/video/1234567890"
    
    success = downloader.download_video(url)
    
    if success:
        print("✓ Download successful!")
    else:
        print("✗ Download failed!")


def example_custom_filename():
    """Example: Download with custom filename."""
    print("\n" + "="*60)
    print("Example 2: Custom Filename")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    url = "https://www.tiktok.com/@user/video/1234567890"
    custom_name = "my_favorite_video.mp4"
    
    success = downloader.download_video(url, filename=custom_name)
    
    if success:
        print(f"✓ Video saved as: {custom_name}")


def example_batch_download():
    """Example: Download multiple videos."""
    print("\n" + "="*60)
    print("Example 3: Batch Download")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    urls = [
        "https://www.tiktok.com/@user1/video/1111111111",
        "https://www.tiktok.com/@user2/video/2222222222",
        "https://www.tiktok.com/@user3/video/3333333333",
    ]
    
    # Download with 3 second delay between each
    results = downloader.download_multiple(urls, delay=3.0)
    
    # Print summary
    success_count = sum(1 for success in results.values() if success)
    print(f"\nDownloaded {success_count}/{len(urls)} videos successfully")
    
    # Print individual results
    for url, success in results.items():
        status = "✓" if success else "✗"
        print(f"{status} {url}")


def example_custom_directory():
    """Example: Download to custom directory."""
    print("\n" + "="*60)
    print("Example 4: Custom Output Directory")
    print("="*60)
    
    custom_dir = Path("my_tiktok_videos")
    downloader = TikTokDownloader(output_dir=str(custom_dir))
    
    url = "https://www.tiktok.com/@user/video/1234567890"
    
    success = downloader.download_video(url)
    
    if success:
        print(f"✓ Video saved to: {custom_dir.absolute()}")


def example_shortened_url():
    """Example: Handle shortened TikTok URLs."""
    print("\n" + "="*60)
    print("Example 5: Shortened URL")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    # Shortened URL (vm.tiktok.com or vt.tiktok.com)
    shortened_url = "https://vm.tiktok.com/xxxxx"
    
    # The downloader automatically resolves shortened URLs
    success = downloader.download_video(shortened_url)
    
    if success:
        print("✓ Shortened URL resolved and downloaded!")


def example_error_handling():
    """Example: Proper error handling."""
    print("\n" + "="*60)
    print("Example 6: Error Handling")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    urls = [
        "https://www.tiktok.com/@valid/video/1234567890",
        "https://invalid-url.com",  # Invalid URL
        "https://www.tiktok.com/@user/video/9999999999",  # May not exist
    ]
    
    for url in urls:
        try:
            print(f"\nAttempting: {url}")
            success = downloader.download_video(url)
            
            if success:
                print(f"✓ Success")
            else:
                print(f"✗ Failed - check logs for details")
                
        except Exception as e:
            print(f"✗ Exception: {e}")


def example_with_context_manager():
    """Example: Using the downloader in a managed context."""
    print("\n" + "="*60)
    print("Example 7: Context Manager Pattern")
    print("="*60)
    
    # While TikTokDownloader doesn't implement __enter__/__exit__,
    # we can create a wrapper for resource management
    
    class ManagedDownloader:
        def __init__(self, output_dir="downloads"):
            self.downloader = None
            self.output_dir = output_dir
            
        def __enter__(self):
            self.downloader = TikTokDownloader(output_dir=self.output_dir)
            return self.downloader
            
        def __exit__(self, exc_type, exc_val, exc_tb):
            # Cleanup if needed
            if self.downloader and self.downloader.session:
                self.downloader.session.close()
            return False
    
    with ManagedDownloader("downloads") as downloader:
        url = "https://www.tiktok.com/@user/video/1234567890"
        success = downloader.download_video(url)
        print(f"Download {'successful' if success else 'failed'}")


def example_check_video_info():
    """Example: Extract video information without downloading."""
    print("\n" + "="*60)
    print("Example 8: Extract Video Information")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    url = "https://www.tiktok.com/@user/video/1234567890"
    
    # Extract video ID
    video_id = downloader.extract_video_id(url)
    print(f"Video ID: {video_id}")
    
    if video_id:
        # Get video information
        video_info = downloader.get_video_info_api(video_id)
        
        if video_info:
            print("✓ Video information retrieved!")
            # You can access various metadata here
            print(f"Video data available: {bool(video_info.get('video'))}")
        else:
            print("✗ Could not retrieve video information")


def interactive_example():
    """Example: Interactive download session."""
    print("\n" + "="*60)
    print("Interactive Download Session")
    print("="*60)
    
    downloader = TikTokDownloader(output_dir="downloads")
    
    while True:
        print("\nOptions:")
        print("1. Download single video")
        print("2. Download multiple videos")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            url = input("Enter TikTok URL: ").strip()
            if url:
                success = downloader.download_video(url)
                print("✓ Success!" if success else "✗ Failed!")
                
        elif choice == '2':
            print("Enter URLs (one per line, empty line to finish):")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)
            
            if urls:
                results = downloader.download_multiple(urls)
                success_count = sum(1 for s in results.values() if s)
                print(f"\n✓ Downloaded {success_count}/{len(urls)} videos")
                
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


def main():
    """Run all examples (commented out to prevent accidental execution)."""
    print("\n" + "="*60)
    print("TikTok Downloader - Example Usage")
    print("="*60)
    print("\nThis file contains various examples of using the TikTok Downloader.")
    print("Edit the file and uncomment the examples you want to run.")
    print("\nAvailable examples:")
    print("1. example_single_download() - Download a single video")
    print("2. example_custom_filename() - Use custom filename")
    print("3. example_batch_download() - Download multiple videos")
    print("4. example_custom_directory() - Use custom output directory")
    print("5. example_shortened_url() - Handle shortened URLs")
    print("6. example_error_handling() - Proper error handling")
    print("7. example_with_context_manager() - Resource management")
    print("8. example_check_video_info() - Extract video information")
    print("9. interactive_example() - Interactive session")
    
    # Uncomment the examples you want to run:
    # example_single_download()
    # example_custom_filename()
    # example_batch_download()
    # example_custom_directory()
    # example_shortened_url()
    # example_error_handling()
    # example_with_context_manager()
    # example_check_video_info()
    # interactive_example()


if __name__ == "__main__":
    main()
