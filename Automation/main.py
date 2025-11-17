import schedule
import time
from datetime import datetime

def run():
    print(f'this is a message | time is { datetime.now() }')

schedule.every(2).to(6).seconds.do(run)

while True:
    schedule.run_pending()
    time.sleep(4)