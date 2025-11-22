"""
TikTok Video Downloader - GUI Version
Professional graphical interface using tkinter
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path
from tiktok_downloader import TikTokDownloader
import logging


class TikTokDownloaderGUI:
    """Professional GUI for TikTok video downloader."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("TikTok Video Downloader - Professional Edition")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Initialize downloader
        self.downloader = None
        self.download_dir = Path("downloads")
        
        self._setup_ui()
        self._setup_logging()
        
    def _setup_ui(self):
        """Setup the user interface."""
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="TikTok Video Downloader",
            font=('Arial', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # URL Input
        url_frame = ttk.LabelFrame(main_frame, text="Video URL", padding="10")
        url_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        url_frame.columnconfigure(0, weight=1)
        
        self.url_entry = ttk.Entry(url_frame, font=('Arial', 10))
        self.url_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        paste_btn = ttk.Button(url_frame, text="Paste", command=self._paste_url)
        paste_btn.grid(row=0, column=1)
        
        # Multiple URLs
        multi_url_frame = ttk.LabelFrame(main_frame, text="Multiple URLs (one per line)", padding="10")
        multi_url_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        multi_url_frame.columnconfigure(0, weight=1)
        multi_url_frame.rowconfigure(0, weight=1)
        
        self.multi_url_text = scrolledtext.ScrolledText(
            multi_url_frame, 
            height=5, 
            font=('Arial', 9),
            wrap=tk.WORD
        )
        self.multi_url_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Output directory
        dir_frame = ttk.Frame(main_frame)
        dir_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        dir_frame.columnconfigure(1, weight=1)
        
        ttk.Label(dir_frame, text="Save to:").grid(row=0, column=0, padx=(0, 5))
        
        self.dir_entry = ttk.Entry(dir_frame, font=('Arial', 9))
        self.dir_entry.insert(0, str(self.download_dir.absolute()))
        self.dir_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        
        browse_btn = ttk.Button(dir_frame, text="Browse", command=self._browse_directory)
        browse_btn.grid(row=0, column=2)
        
        # Log output
        log_frame = ttk.LabelFrame(main_frame, text="Download Log", padding="10")
        log_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=10,
            font=('Consolas', 9),
            wrap=tk.WORD,
            state='disabled'
        )
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=3)
        
        self.download_btn = ttk.Button(
            button_frame,
            text="Download Single",
            command=self._download_single,
            width=15
        )
        self.download_btn.grid(row=0, column=0, padx=5)
        
        self.multi_download_btn = ttk.Button(
            button_frame,
            text="Download Multiple",
            command=self._download_multiple,
            width=15
        )
        self.multi_download_btn.grid(row=0, column=1, padx=5)
        
        self.clear_btn = ttk.Button(
            button_frame,
            text="Clear",
            command=self._clear_fields,
            width=15
        )
        self.clear_btn.grid(row=0, column=2, padx=5)
        
    def _setup_logging(self):
        """Setup logging to GUI text widget."""
        class TextHandler(logging.Handler):
            def __init__(self, text_widget):
                super().__init__()
                self.text_widget = text_widget
                
            def emit(self, record):
                msg = self.format(record)
                
                def append():
                    self.text_widget.configure(state='normal')
                    self.text_widget.insert(tk.END, msg + '\n')
                    self.text_widget.configure(state='disabled')
                    self.text_widget.see(tk.END)
                
                self.text_widget.after(0, append)
        
        text_handler = TextHandler(self.log_text)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        text_handler.setFormatter(formatter)
        
        logger = logging.getLogger()
        logger.addHandler(text_handler)
        logger.setLevel(logging.INFO)
        
    def _paste_url(self):
        """Paste URL from clipboard."""
        try:
            clipboard_content = self.root.clipboard_get()
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, clipboard_content)
        except:
            pass
    
    def _browse_directory(self):
        """Browse for output directory."""
        directory = filedialog.askdirectory(initialdir=self.download_dir)
        if directory:
            self.download_dir = Path(directory)
            self.dir_entry.delete(0, tk.END)
            self.dir_entry.insert(0, str(self.download_dir))
    
    def _clear_fields(self):
        """Clear input fields."""
        self.url_entry.delete(0, tk.END)
        self.multi_url_text.delete('1.0', tk.END)
        self.log_text.configure(state='normal')
        self.log_text.delete('1.0', tk.END)
        self.log_text.configure(state='disabled')
    
    def _log_message(self, message):
        """Add message to log."""
        self.log_text.configure(state='normal')
        self.log_text.insert(tk.END, message + '\n')
        self.log_text.configure(state='disabled')
        self.log_text.see(tk.END)
    
    def _enable_buttons(self, enabled=True):
        """Enable or disable download buttons."""
        state = 'normal' if enabled else 'disabled'
        self.download_btn.config(state=state)
        self.multi_download_btn.config(state=state)
        
        if not enabled:
            self.progress.start()
        else:
            self.progress.stop()
    
    def _download_single(self):
        """Download single video."""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Warning", "Please enter a TikTok video URL")
            return
        
        def download_thread():
            try:
                self._enable_buttons(False)
                self.downloader = TikTokDownloader(output_dir=str(self.download_dir))
                success = self.downloader.download_video(url)
                
                if success:
                    self.root.after(0, lambda: messagebox.showinfo(
                        "Success", 
                        "[SUCCESS] Video downloaded successfully!"
                    ))
                else:
                    self.root.after(0, lambda: messagebox.showerror(
                        "Error", 
                        "[FAILED] Failed to download video. Check the log for details."
                    ))
            finally:
                self.root.after(0, lambda: self._enable_buttons(True))
        
        thread = threading.Thread(target=download_thread, daemon=True)
        thread.start()
    
    def _download_multiple(self):
        """Download multiple videos."""
        urls_text = self.multi_url_text.get('1.0', tk.END).strip()
        
        if not urls_text:
            messagebox.showwarning("Warning", "Please enter TikTok video URLs")
            return
        
        urls = [url.strip() for url in urls_text.split('\n') if url.strip()]
        
        if not urls:
            messagebox.showwarning("Warning", "No valid URLs found")
            return
        
        def download_thread():
            try:
                self._enable_buttons(False)
                self.downloader = TikTokDownloader(output_dir=str(self.download_dir))
                results = self.downloader.download_multiple(urls)
                
                success_count = sum(1 for v in results.values() if v)
                message = f"Downloaded {success_count} out of {len(urls)} videos successfully"
                
                self.root.after(0, lambda: messagebox.showinfo("Completed", message))
            finally:
                self.root.after(0, lambda: self._enable_buttons(True))
        
        thread = threading.Thread(target=download_thread, daemon=True)
        thread.start()


def main():
    """Launch GUI application."""
    root = tk.Tk()
    app = TikTokDownloaderGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
