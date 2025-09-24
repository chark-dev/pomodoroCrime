import time
import subprocess

def notify(title, message):
    subprocess.run([
        "osascript", "-e",
        f'display notification "{message}" with title "{title}"'
    ])

def pomodoro(work=25, short_break=5, long_break=15, cycles=4):
    cycle_count = 0
    while True:
        # Work session
        notify("Pomodoro", "Focus for 25 minutes!")
        time.sleep(work * 60)

        cycle_count += 1
        if cycle_count % cycles == 0:
            # Long break every 4 pomodoros
            notify("Break Time", f"Take a {long_break}-minute long break!")
            time.sleep(long_break * 60)
        else:
            # Short break
            notify("Break Time", f"Take a {short_break}-minute break!")
            time.sleep(short_break * 60)

if __name__ == "__main__":
    pomodoro()
