from pathlib import Path
import Module.main_validasi as al
from datetime import datetime
from Service.hashing import Hash
from Service.sql import Database as db
from helpers.waktu import Time
from helpers.kolom import muncul
from login_ulang.main import maine


def utama():
    sts =1
    try:
      eml =al.email_vali()
      passwor =al.password()
      timess =Time.jam()
      Hash.hash_in(eml,passwor,timess,sts)
    except Exception as m:
       print(f"error:{m}")
      
        
if __name__ =="__main__":
   retry = 0
   conf =db()
   while True:
      muncul(retry)
      klm =al.pilih()
      if klm == 1:
         retry += 1
         utama()
      if klm == 2:
         retry += 1
         maine()
      if klm == 3:
         conf.closed()
         break
      
      