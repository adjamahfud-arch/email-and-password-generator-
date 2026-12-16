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
