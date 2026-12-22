import sys
import Module.main_validasi as mv
from Service.sql import Database as db
from Service.hashing import Std_hashing as sh

#fungsi untuk keluar jika user terus salah
def get_out(kesempatan, salah):
    if not kesempatan > salah:
       print("kesempatan habis keluar dari program")
       sys.exit()

#fungsi untuk menjalan kan program 
def maine():
   verity =db()
   change = 3
   invalid = 0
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
   maine()
  

                
                