"""
World Clock - Python Timezone Utility
A modern GUI application to display real-time clocks for three locations:
India, Oakland (California), and London (UK)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

try:
    import pytz
except ImportError:
    messagebox.showerror("Missing Dependency", "Please install pytz:\npip install pytz")
    raise

# Define the timezones for display
TIMEZONES = {
    'India (Asia/Kolkata)': 'Asia/Kolkata',
    'Oakland, California (America/Los_Angeles)': 'America/Los_Angeles',
    'London, UK (Europe/London)': 'Europe/London',
}


class TimezoneApp(tk.Tk):
    """Main application window for the World Clock utility."""
    
    def __init__(self):
        """Initialize the application window and widgets."""
        super().__init__()
        self.title("World Clock Utility")
        self.geometry("650x320")
        self.resizable(False, False)
        self.configure(bg="#f0f0f0")
        self.center_window(650, 320)
        self.labels = {}
        self.create_widgets()
        self.update_times()

    def center_window(self, width, height):
        """Center the window on the screen.
        
        Args:
            width (int): Window width in pixels
            height (int): Window height in pixels
        """
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):
        """Create and layout all UI widgets."""
        # Header with modern styling
        header_frame = tk.Frame(self, bg='#1976d2', height=50)
        header_frame.pack(fill='x', padx=20, pady=(20, 0))
        header_frame.pack_propagate(False)
        
        header = tk.Label(header_frame, text="🌍 World Clock", 
                         font=("Segoe UI", 18, "bold"), 
                         bg='#1976d2', fg='#ffffff')
        header.pack(expand=True)

        # Main content frame
        content_frame = tk.Frame(self, bg='#ffffff', relief='solid', borderwidth=1)
        content_frame.pack(fill='both', expand=True, padx=20, pady=(10, 20))

        # Add locations and times
        locations_data = [
            ("🇮🇳 India (Asia/Kolkata)", 'Asia/Kolkata'),
            ("🇺🇸 Oakland, California", 'America/Los_Angeles'),
            ("🇬🇧 London, UK", 'Europe/London')
        ]

        for idx, (display_name, tz_key) in enumerate(locations_data):
            # Location frame
            loc_frame = tk.Frame(content_frame, bg='#ffffff')
            loc_frame.pack(fill='x', padx=25, pady=(15, 10))
            
            # Location label
            location_label = tk.Label(loc_frame, text=display_name, 
                                     font=("Segoe UI", 12), 
                                     bg='#ffffff', fg='#333333',
                                     anchor='w')
            location_label.pack(side='left', fill='x', expand=True)
            
            # Time label with background
            time_frame = tk.Frame(loc_frame, bg='#e3f2fd', relief='solid', borderwidth=1)
            time_frame.pack(side='right')
            
            time_label = tk.Label(time_frame, text="--:--:--", 
                                font=("Consolas", 13, "bold"), 
                                bg='#e3f2fd', fg='#0d47a1',
                                padx=15, pady=5)
            time_label.pack()
            
            # Store reference using original TIMEZONES key
            original_key = list(TIMEZONES.keys())[idx]
            self.labels[original_key] = time_label

    def update_times(self):
        """Update the time display for all locations.
        
        This method is called every second to refresh the time displays.
        """
        for location, tz_name in TIMEZONES.items():
            try:
                tz = pytz.timezone(tz_name)
                now = datetime.now(tz)
                time_str = now.strftime("%Y-%m-%d %H:%M:%S")
                self.labels[location].config(text=time_str)
            except Exception as e:
                self.labels[location].config(text="Error")
        # Schedule the next update after 1 second (1000 milliseconds)
        self.after(1000, self.update_times)

if __name__ == "__main__":
    app = TimezoneApp()
    app.mainloop()
