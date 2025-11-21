import pymysql as mysql
myob = mysql.connect(
    host="localhost",
    user="root",
    passwd="",
    database="test2"
)
cursor = myob.cursor();
try:
    q ="insert into user(name,email) values(%s,%s)"
    v=[('Johny','johny@gmail.com'),('Rahul','rahul@gamil.com')]
    cursor.executemany(q,v)
    myob.commit()
    print("Insert Success")

except:
    print("Insert Failed")