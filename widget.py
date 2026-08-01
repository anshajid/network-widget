import tkinter as tk
import psutil
import threading
from PIL import Image, ImageDraw
import pystray

class NetworkWidget:
    def __init__(self, root):
        self.root = root
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.8)
        self.root.configure(bg='#1e1e1e')
        
        self.label = tk.Label(
            self.root, 
            text="↑ 0.0 KB/s\n↓ 0.0 KB/s", 
            fg="#ffffff", 
            bg="#1e1e1e", 
            font=("Segoe UI", 10, "bold"), 
            justify="left"
        )
        self.label.pack(padx=10, pady=8)
        
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        
        # Position in bottom right, above taskbar (approx 50px)
        x = sw - w - 20
        y = sh - h - 60
        self.root.geometry(f"+{x}+{y}")
        
        # Dragging functionality
        self.root.bind("<Button-1>", self.start_move)
        self.root.bind("<B1-Motion>", self.do_move)
        
        self.last_sent = 0
        self.last_recv = 0
        
        try:
            net_io = psutil.net_io_counters()
            self.last_sent = net_io.bytes_sent
            self.last_recv = net_io.bytes_recv
        except Exception:
            pass
            
        self.update_speed()
        
    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")
        
    def format_speed(self, bytes_per_sec):
        kb = bytes_per_sec / 1024
        if kb >= 1024:
            mb = kb / 1024
            return f"{mb:.1f} MB/s"
        else:
            return f"{kb:.1f} KB/s"

    def update_speed(self):
        try:
            net_io = psutil.net_io_counters()
            sent = net_io.bytes_sent
            recv = net_io.bytes_recv
            
            upload_speed = sent - self.last_sent
            download_speed = recv - self.last_recv
            
            self.last_sent = sent
            self.last_recv = recv
            
            # handle negative values just in case counters reset
            if upload_speed < 0: upload_speed = 0
            if download_speed < 0: download_speed = 0
            
            up_text = self.format_speed(upload_speed)
            down_text = self.format_speed(download_speed)
            
            self.label.config(text=f"↑ {up_text}\n↓ {down_text}")
        except Exception:
            self.label.config(text="↑ Err\n↓ Err")
            
        # Update every 1000ms (1 second)
        self.root.after(1000, self.update_speed)

def create_image():
    # Create a simple icon for the system tray
    width = 64
    height = 64
    image = Image.new('RGBA', (width, height), color=(0, 0, 0, 0))
    dc = ImageDraw.Draw(image)
    # Up arrow (upload)
    dc.polygon([(32, 10), (16, 28), (48, 28)], fill="#4CAF50")
    # Down arrow (download)
    dc.polygon([(32, 54), (16, 36), (48, 36)], fill="#2196F3")
    return image

def main():
    root = tk.Tk()
    app = NetworkWidget(root)
    
    # Tray icon reference to stop it properly
    tray_icon = None

    def on_quit(icon, item):
        icon.stop()
        root.after(0, root.destroy)
        
    def setup_tray():
        nonlocal tray_icon
        tray_icon = pystray.Icon("NetworkWidget", create_image(), "Network Speed", menu=pystray.Menu(
            pystray.MenuItem("Quit", on_quit)
        ))
        tray_icon.run()

    # Run pystray in a separate thread so it doesn't block tkinter's mainloop
    tray_thread = threading.Thread(target=setup_tray, daemon=True)
    tray_thread.start()
    
    root.mainloop()

if __name__ == '__main__':
    main()
