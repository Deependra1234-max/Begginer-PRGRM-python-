import time
def clock(end,start=0):
    for x in range(start,end+1):
        print(x)
        time.sleep(0.3)
    print("time over")

clock(10,0)
 