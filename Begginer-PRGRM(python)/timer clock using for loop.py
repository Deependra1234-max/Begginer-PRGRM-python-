#timer watch

import time

sleep_for=int(input("enter the time in sec: "))
for x in reversed(range(0,sleep_for)):
    seconds= x%60
    minutes= int(x/60)%60
    hours= int(x/3600)%60
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("times up")