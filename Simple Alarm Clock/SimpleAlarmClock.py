import time
from datetime import datetime
import playsound  # pip install playsound==1.2.2

def alarm_clock(alarm_time):
    print(f" Alarm set for {alarm_time}...")
    
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print(" Wake up! It's time!")
            playsound.playsound("song.mp3")  # You need to have an alarm.mp3 file
            break
        time.sleep(30)  # Check every second

def main():
    alarm_time = input("Enter alarm time (HH:MM:SS in 24-hour format): ")
    try:
        time.strptime(alarm_time, "%H:%M:%S")  # Validate time format
        alarm_clock(alarm_time)
    except ValueError:
        print(" Invalid time format. Please use HH:MM:SS format.")

if __name__ == "__main__":
    main()
