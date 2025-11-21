import pymysql as ms

myobj = ms.connect(
    host="localhost",
    user="root",
    password="",

)

cursor = myobj.cursor()
try:
    db ="create database test2"
    cursor.execute(db)
    print("Database Created")

except:
     print("Database error")