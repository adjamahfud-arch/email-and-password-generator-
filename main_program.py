from pathlib import Path
import main_validasi as al
from datetime import datetime
from Service.hashing import Hash
from Service.sql import Database as db
from helpers.waktu import Time
from helpers.kolom import crud, sapa


def main():
    sts =1
    try:
      eml =al.email_vali()
      passwor =al.password()
      timess =Time.jam()
      Hash.hash_in(eml,passwor,timess,sts)
    except Exception as m:
       print(f"error:{m}")
      
        
if __name__ =="__main__":
   conf =db()
   while True:
      sapa()
      crud()
      klm =al.pilih()
      if klm == 1:
         main()
      if klm == 3:
         conf.closed()
         break
      
      