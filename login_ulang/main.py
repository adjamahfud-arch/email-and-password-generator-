from storage import Tampung
from pathlib import Path
import sys
import json

parent =Path(__file__).resolve().parent.parent
sys.path.insert(0, str(parent))

import Module.main_validasi as mv
from Service.sql import Database as db
from Service.hashing import Std_hashing as sh

class Cocok:
     def __init__(self,salah: int =0) -> None:
         self.data_base =Tampung.load_file()
         self.kesempatan =3
         self.salah =salah
       
     def cocok(self,email: str ,password: str) -> True | False | None:
         if not self.data_base:
            print("data msih kosong")
            return
         for k in self.data_base:
             if k.email == email and k.password == password:
                print("berhasil masuk")
                return True
             
         print(f"email atau password anda salah")
         self.salah +=1
         return False
       
     def keluar(self):
         if not self.kesempatan > self.salah:
            print("kesempatan habis keluar dari program")
            return True

def get_out(kesempatan, salah):
    if not kesempatan > salah:
       print("kesempatan habis keluar dari program")
       sys.exit()
      
def main():
   verity =db()
   change = 3
   invalid = 0
   cc =Cocok()
   while True:
      emaill =mv.email_vali()
      keyy =mv.password()
      trans =sh.hash_email(emaill)
      trans_ =sh.hash_sandi(keyy)
      hasil =verity.cocokan(trans,trans_)
      if hasil:
         break
      else:
         invalid += 1
         get_out(change, invalid)
         continue
      
if __name__ =="__main__":
   main()
  

                
                