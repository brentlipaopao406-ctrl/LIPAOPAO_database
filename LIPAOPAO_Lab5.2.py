import sqlite3



# RBAC CONFIGURATION
RBAC_ROLES = {
    # for faculty account
    "System Admin" :{
        "allowed_actions" : ["*"], # means all actions are allowed
        "allowed_resources" : ["*"] # means all resources/table are allowed
    },
    
    # for student account
    "DataEntryClerk" :{
        "allowed_actions" : ["SELECT"],
        "allowed_resources" : ["Student"]
    }
}

class AuthenticationError(Exception):
    pass

class Assign_privilage:
    def __init__(self):
        self.conn = sqlite3.connect('_db.db')
        self.current_user = None
        self.current_role = None
        # self.setup_database()

    def setup_database(self):
        cursor = self.conn.cursor()

        # CREATE TABLE
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS System Admin(
                id TEXT PRIMARY KEY,
                f_name TEXT,
                dept TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT DataEntryClerk(
                id TEXT PRIMARY KEY,
                s_name TEXT,
                course TEXT,
                grade REAL
            )
        ''')

       

        
        cursor.execute('''
            INSERT INTO AppUser(username, password, role)
            VALUES
                ("admin", "pass123", "System Administrator"),
                ("student", "pass123", "DataEntryClerk")
        ''')

        self.conn.commit()

    def addStudent(self):
        cursor = self.conn.cursor()

        s_id = input("Enter Student ID: ")
        s_name = input("Enter Student Name: ")
        s_course = input("Enter Student Course: ")
        s_grade = float(input("Enter Grade: "))

        cursor.execute('''
            INSERT INTO Student(id, s_name, course, grade)
            VALUES (?, ?, ?, ?)
        ''',(s_id,s_name,s_course,s_grade))

        self.conn.commit()

    def viewStudent(self):

        cursor = self.conn.cursor()

        cursor.execute('''
            SELECT * FROM Student
        ''')

        count = 0
        for id, s_name, course, grade in cursor.fetchall():
            count = count +1
            print(f'''
            {"-"*30}
            [Student #{count}
            Student ID: {id}
            Student Name: {s_name}
            Student Course: {course}
            Student Grade: {grade}
            ''')



    def System_dmin(self):
        print("-"*30)
        print("[1] Add Student")
        print("[2] View Student")

        choice = int(input("Enter the number: "))

        if choice == 1:
            print("You can now add student")
            self.addStudent()
        elif choice == 2:
            print("You can view Students List")
            self.viewStudent()
        else:
            print("Not on the choices")





    def login(self, username, password):

        cursor = self.conn.cursor()

        cursor.execute('''
            SELECT role 
            FROM AppUser
            WHERE username = ?
            AND password = ?
        ''',(username, password))

        result = cursor.fetchone()

        if result:
            self.current_user = username
            self.current_role = result[0]

            if self.current_role == "FacultyAccount":
                print(f"Welcome Back FACULTY")
                self.facultyFunction()
            else:
                print(f"Welcome Back STUDENT")

        else:
            raise AuthenticationError("Account does not exist!")





def main():
    print("-"*30)
    print("WELCOME TO SPUS SYSTEM")
    print("-"*30)
    username = input("Username: ")
    password = input("Password: ")
    print("-"*30)

    session = (Assign_privilage)
    session.login(username, password)
    


if __name__ == "__main__":
    main()