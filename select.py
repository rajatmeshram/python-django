import pymysql as mysql
myob = mysql.connect(
    host="localhost",
    user="root",
    passwd="",
    db="test2",
)
cursor = myob.cursor()

try:
    q='select * from user'
    cursor.execute(q)
    data = cursor.fetchall()
    print(data)
    for s in data:
        print(s)
except:
    print("Error")