import hashlib
import sys
from pathlib import Path

file =Path(
    "/storage/emulated/0/validasi-email/Service"
)
sys.path.insert(0, str(file))
from sql import Database as db

class Hash:
   @staticmethod
   def hash_in(email: str,sandi: str,time: str,stat: int) -> None:
       data =db()
       ubah =hashlib.sha256(email.encode()).hexdigest()
       ubah1 =hashlib.sha256(sandi.encode()).hexdigest()
       data.simpan(ubah,ubah1,time,stat)

class Std_hashing:
   @staticmethod
   def hash_email(eml: str):
       hashing =hashlib.sha256(eml.encode()).hexdigest()
       return hashing
     
   @staticmethod 
   def hash_sandi(sandi: str):
       hash_ =hashlib.sha256(sandi.encode()).hexdigest()
       return hash_

if __name__ =="__main__":
   hash =Std_hashing.hash_sandi("123456789")
   print(hash)
   
