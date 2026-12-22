import sqlite3

class Database:
   def __init__(self):
       self.con =sqlite3.connect("Data/File.db")
       self.creat()
       self.con.row_factory=sqlite3.Row
     
   #method untuk membuat tabel
   def creat(self):
       self.con.execute("""
           CREATE TABLE IF NOT EXISTS data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL,
                password TEXT NOT NULL,
                waktu VARCHAR(15) NOT NULL,
                status INT NOT NULL DEFAULT 0 CHECK (status IN (0,1)) 
           )
           """)
       self.con.commit()
     
   #method untuk menyimpan data 
   def simpan(self,email: str,sandi: str,waktu: str,status: int) -> None:
       cursor =self.con.cursor()
       cursor.execute("""
            INSERT INTO data (email,password,waktu,status) VALUES (?,?,?,?)
            """,
            (email,sandi,waktu,status)   
      )
       self.con.commit()
       if cursor.rowcount ==0:
         print("data gagal di simpan")
       else:
         print("data berhasil tersimpan")

   def closed(self):
       self.con.close()
     
   def ambil(self,em):
       cursor =self.con.cursor()
       cursor.execute("""
          SELECT email, password FROM data 
          WHERE email == ?
          """,
          (em,)
       )
       return cursor.fetchone()

   def cocokan(self,email: str,sandi: str) -> None:
       kumpul =self.ambil(email)
       if kumpul is None:
          print("email tidak di temukan")
          return False
       if kumpul["password"] == sandi:
          print("password benar,berhasil masuk")
          return True
       else:
          print("password tidak valid")
          return False

if __name__ =="__main__":
   db =Database()
   db.cocokan()