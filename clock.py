import tkinter as tk
from datetime import datetime, timezone, timedelta

class ESTClock:
    def __init__(self, root):
        self.root = root
        self.root.title("EST Analog Clock")
        self.root.geometry("400x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        # Canvas for drawing
        self.canvas = tk.Canvas(root, width=400, height=400, bg="#f0f0f0", highlightthickness=0)
        self.canvas.pack()

        # Clock center and radius
        self.cx = 200
        self.cy = 200
        self.radius = 150

        # Start the clock
        self.update_clock()

    def get_est_time(self):
        """Get current time in EST (UTC-5)."""
        utc_now = datetime.now(timezone.utc)
        est_offset = timedelta(hours=-5)
        est_time = utc_now + est_offset
        return est_time.time()

    def draw_clock_face(self):
        """Draw the clock face with hour markers."""
        # Clear canvas
        self.canvas.delete("all")

        # Draw white circle with black outline
        self.canvas.create_oval(
            self.cx - self.radius, self.cy - self.radius,
            self.cx + self.radius, self.cy + self.radius,
            fill="white", outline="black", width=3
        )

        # Draw hour markers
        for i in range(12):
            angle = i * 30 - 90  # 0 degrees at 12 o'clock
            import math
            rad = math.radians(angle)

            # Cardinal markers (12, 3, 6, 9) are longer and thicker
            if i % 3 == 0:
                inner_r = self.radius - 15
                width = 3
            else:
                inner_r = self.radius - 10
                width = 2

            x1 = self.cx + inner_r * math.cos(rad)
            y1 = self.cy + inner_r * math.sin(rad)
            x2 = self.cx + self.radius * math.cos(rad)
            y2 = self.cy + self.radius * math.sin(rad)

            self.canvas.create_line(x1, y1, x2, y2, fill="black", width=width)

    def draw_hands(self, hours, minutes, seconds):
        """Draw the clock hands at given positions."""
        import math

        # Second hand (red, thin, long)
        sec_angle = math.radians(seconds * 6 - 90)
        sec_x = self.cx + 110 * math.cos(sec_angle)
        sec_y = self.cy + 110 * math.sin(sec_angle)
        self.canvas.create_line(self.cx, self.cy, sec_x, sec_y, fill="red", width=2)

        # Minute hand (black, medium)
        min_angle = math.radians(minutes * 6 + seconds * 0.1 - 90)
        min_x = self.cx + 90 * math.cos(min_angle)
        min_y = self.cy + 90 * math.sin(min_angle)
        self.canvas.create_line(self.cx, self.cy, min_x, min_y, fill="black", width=4)

        # Hour hand (black, short, thick)
        hour_angle = math.radians((hours % 12) * 30 + minutes * 0.5 - 90)
        hour_x = self.cx + 60 * math.cos(hour_angle)
        hour_y = self.cy + 60 * math.sin(hour_angle)
        self.canvas.create_line(self.cx, self.cy, hour_x, hour_y, fill="black", width=6)

        # Center dot
        self.canvas.create_oval(self.cx - 5, self.cy - 5, self.cx + 5, self.cy + 5, fill="black")

    def update_clock(self):
        """Update the clock display every second."""
        est_time = self.get_est_time()
        hours = est_time.hour
        minutes = est_time.minute
        seconds = est_time.second

        self.draw_clock_face()
        self.draw_hands(hours, minutes, seconds)

        # Schedule next update in 1000ms
        self.root.after(1000, self.update_clock)


if __name__ == "__main__":
    root = tk.Tk()
    clock = ESTClock(root)
    root.mainloop()