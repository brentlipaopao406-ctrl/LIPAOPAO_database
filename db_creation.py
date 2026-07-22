# import library of sqlites
import sqlite3

def run_interactive_db():

    conn = sqlite3.connect("University")
    
    #connect to the database
    cursor = conn.cursor()


    #create stuent table

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Student(
    sid INTEGER PRIMARY KEY,
    name TEXT,
    gpa REAL
    
    )
''')    

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course(
    cid INTEGER PRIMARY KEY,
    prof TEXT,
    sem TEXT,
    dept TEXT
    
    )
    
''')


    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Enrolled(
    cid TEXT,
    grade TEXT,
    studid INTEGER,


    primary KEY(cid, studid)
    FOREIGN KEY (cid) REFERENCES Course (cid)
    FOREIGN KEY (studid) REFERENCES Student (sid)    
    )
''')


    s_id = int(input("Enter unique Student ID(e.g. 101): "))
    s_name = input("Enter the Student's FULL NAME: ") 
    s_gpa = float(input("Eneter the Student's GPA(e.g. 3.89): "))


    cursor.execute('INSERT INTO Student (sid, name, gpa) VALUES (?,?,?)', (s_id, s_name, s_gpa))
    print(f"Student {s_name} added successfully")


if __name__ == '__main__':
    run_interactive_db()