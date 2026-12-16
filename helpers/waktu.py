from datetime import datetime

format ="%H:%M %d %A %m %Y"

class Time:
   @staticmethod
   def jam():
       wkt =datetime.now().strftime(format)
       return wkt