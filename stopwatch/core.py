import winsound
import time
class Stopwatch:

    def __init__(self,hours,minutes,seconds):
        self.__hours = hours
        self.__minutes = minutes
        self.__seconds = seconds
        self.__original_time = self.__hours * 3600 + self.__minutes * 60 + self.__seconds
        self.__total_seconds = 0
        self.__is_paused = False
        self.__is_started = False
        self.__is_finished = False
        self.__is_alarm_enabled = True
        self.__count_up = False

    def calculate_total_time(self):
        if self.__count_up:
            self.__total_seconds = 0
        else:
            self.__original_time = self.__hours * 3600 + self.__minutes * 60 + self.__seconds
            self.__total_seconds = self.__original_time

    def display_time(self):
        print(self.format_time())

    def set_hours(self,userinput):
        self.__hours = userinput

    def set_minutes(self,userinput):
        self.__minutes = userinput
        
    def set_seconds(self,userinput):
        self.__seconds = userinput

    def is_started(self):
        return self.__is_started

    def is_paused(self):
        return self.__is_paused

    def is_finished(self):
        return self.__is_finished

    def is_alarm_enabled(self):
        return self.__is_alarm_enabled

    def get_total_seconds(self):
        return self.__total_seconds

    def get_original_time(self):
        return self.__original_time
    
    def format_time(self):
        hours = str(self.__total_seconds//3600)
        minutes = str((self.__total_seconds % 3600) // 60)
        seconds = str(self.__total_seconds%60)
        if len(hours) == 1:
            hours = "0" + hours
        if len(minutes) == 1:
            minutes = "0" + minutes
        if len(seconds) == 1:
            seconds = "0" + seconds
        return f"{hours}:{minutes}:{seconds}"

    def tick(self):
        if self.__count_up:
            self.__total_seconds += 1
        else:
            self.__total_seconds -= 1

    def reset(self):
        if self.__count_up:
            self.__total_seconds = 0
        else:
            self.__total_seconds = self.__original_time
        self.__is_finished = False

    def pause(self):
        self.__is_paused = True

    def unpause(self):
        self.__is_paused = False

    def start(self):
        self.calculate_total_time()
        self.__is_started = True
    
    def enable_alarm(self):
        self.__is_alarm_enabled = True

    def disable_alarm(self):
        self.__is_alarm_enabled = False


    def alarm(self):
        for i in range (4):
            winsound.Beep(1000, 500)
            winsound.Beep(1500, 500)

    def count_up(self):
        self.__count_up = True
        self.__hours = 0
        self.__minutes = 0
        self.__seconds = 0
        self.__total_seconds = 0

    def check_finished(self):
        if self.__count_up and self.__total_seconds >= self.__original_time:
            self.__is_finished = True
        elif not self.__count_up and self.__total_seconds == 0:
            self.__is_finished = True