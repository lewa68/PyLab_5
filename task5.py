import schedule
import time
from datetime import datetime

def print_ku():
    current_hour = datetime.now().hour
    hour_12 = current_hour % 12
    if hour_12 == 0:
        hour_12 = 12
    
    print("Ку" * hour_12)

def main():
    schedule.every().hour.at(":00").do(print_ku)
    
    print("Scheduler started. Press Ctrl+C to stop.")
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
