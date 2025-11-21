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
    v=('John','john@gmail.com')
    cursor.execute(q,v)
    myob.commit()
    print("Insert Success")

except:
    print("Insert Failed")