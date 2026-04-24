import mysql.connector
db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="vscode"
)
mycursor= db.cursor()
print("RMS")
print("INSERT DATA: ")
print("READ DATA: ")
print("UPDATE DATA: ")
print("DELETE DATA: ")
ch=int(input("ENTER ANY NUM FROM 1/4: "))
if ch==1:
    name=input("enter name: ")
    branch=input("enter ur branch: ")
    roll=input("enter ur roll number: ")
    sql="INSERT INTO table2(name,branch,roll)VALUES(%s,%s,%s)"
    value=(name,branch,roll)
    mycursor.execute(sql,value)
    db.commit()
    print("ADDED SUCCESFULLY! ")
elif ch==2:
    show="SELECT * FROM table2"
    mycursor.execute(show)
    result=mycursor.fetchall()
    for row in result:
        print(row)
elif ch==3:
     name = input("Enter name to update: ")
     branch = input("Enter new branch: ")
     roll = input("Enter new roll: ")
     update ="UPDATE table2 SET name =%s,branch=%s,roll=%s" 
     value=(name,branch,roll)  
     mycursor.execute(update,value)   
     db.commit()
     print("Record updated successfully.")  
elif ch == 4:
    name = input("Enter name to delete: ")
    delete = "DELETE FROM table2 WHERE name=%s"
    mycursor.execute(delete,(name,))
    db.commit()
    print("deleted successfully")
else:
    print("Invalid choice.")

    
