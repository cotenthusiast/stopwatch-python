import time
import winsound

def stop_watch():

    hours = int(input("hours: "))
    minutes = int(input("minutes: "))
    seconds = int(input("seconds: "))
    alarm = input("do you want to get notified when the stopwatch reaches 0? (y/n): ")

    total_time = seconds + minutes*60+ hours*60*60

    while total_time >= 1:

        hours = str(total_time//3600)
        minutes = str((total_time % 3600) // 60)
        seconds = str(total_time%60)

        if len(hours) == 1:
            hours = "0" + hours
        if len(minutes) == 1:
            minutes = "0" + minutes
        if len(seconds) == 1:
            seconds = "0" + seconds

        print (f"{hours}:{minutes}:{seconds}")
        total_time -= 1

        time.sleep(1)

    if alarm.upper() == "Y":
        for i in range (4):
            winsound.Beep(1000, 500)
            winsound.Beep(1500, 500)                
    
stop_watch()