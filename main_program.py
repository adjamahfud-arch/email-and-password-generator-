import json
from pathlib import Path
import main_validasi as al
from datetime import datetime
from Service.hashing import Hash
from helpers.waktu import Time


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
   main()  
      
      
      