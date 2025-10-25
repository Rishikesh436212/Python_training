import mysql.connector
db_host="localhost"
db_port=3306
db_user="root" 
db_password="rishikesh@12345"
db_name="dummy" 
def create_connection():
    try:
        connection = mysql.connector.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password,
            database=db_name
        )
        return connection
    except mysql.connector.Error as err:
        print("could not connect to database:", err)
        print("error",err)
        return None
def create_student():
    name=input("enter student name:").strip()
    age=input("enter student age(number):").strip()
    if not name or not age.isdigit():
        print("invalid input. name cannot be empty and age must be a number.")
        return
    age=int(age)
    connection=create_connection()
    if not connection:return
    cur=connection.cursor()
    cur.execute("INSERT INTO student(name,age) values(%s, %s)",(name,age))
    connection.commit()
    print("student record created successfully.")
    cur.close()
    connection.close()
def read_student():
    connection=create_connection()
    if not connection:return
    cur=connection.cursor()
    cur.execute("SELECT * FROM student ORDER BY id")
    rows=cur.fetchall()
    if not rows:
        print("no student records found.")  
    else:
        print("student records:")
        for row in rows:
            print(f"id: {row[0]}, name: {row[1]}, age: {row[2]}")
    cur.close()
    connection.close()
def update_student():
    id=input("enter student id to update:").strip()
    if not id.isdigit():
        print("invalid input. id must be a number.")
        return
    new_name=input("enter new student name:").strip()
    new_age=input("enter new student age(number):").strip()
    if not new_name or not new_age.isdigit():
        print("invalid input. name cannot be empty and age must be a number.")
        return
    new_age=int(new_age)
    connection=create_connection()
    if not connection:return
    cur=connection.cursor()
    cur.execute("UPDATE student SET name=%s, age=%s WHERE id=%s",(new_name,new_age,id))
    if cur.rowcount==0:
        print("no student record found with the given id.")
    else:
        connection.commit()
        print("student record updated successfully.") 
    cur.close()
    connection.close()
def delete_student():
    id=input("enter student id to delete:").strip()
    if not id.isdigit():
        print("invalid input. id must be a number.")
        return
    connection=create_connection()
    if not connection:return
    cur=connection.cursor()
    cur.execute("DELETE FROM student WHERE id=%s",(id,))
    if cur.rowcount==0:
        print("no student record found with the given id.")
    else:
        connection.commit()
        print("student record deleted successfully.") 
    cur.close()
    connection.close()
def main():
    print("Student Management System")
    while True:
        print("\nchoose an option:")
        print("1. create student record")
        print("2. read student records")
        print("3. update student record")
        print("4. delete student record")
        print("5. exit")
        choice=input("enter your choice(1-5):").strip()
        if choice=="1":
            create_student()
        elif choice=="2":
            read_student()
        elif choice=="3":
            update_student()
        elif choice=="4":
            delete_student()
        elif choice=="5":
            print("exiting the program.")
            break
        else:
            print("invalid choice. please enter a number between 1 and 5.")
    
if __name__=="__main__":
    main()