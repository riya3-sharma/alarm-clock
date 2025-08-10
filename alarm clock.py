# alarm clock 
import time
import winsound

def alarm_sound():
    winsound.Beep(1000,1)
    print("Wake up plz")

alarm_time= input("enter alarm time(HH:MM:SS): ")    
print("Alarm is set for",alarm_time)

while True:
   current_time = time.strftime("%H:%M:%S")
   print("current time:" , current_time ,end="\r")

   if current_time==alarm_time:
    alarm_sound()
    break


