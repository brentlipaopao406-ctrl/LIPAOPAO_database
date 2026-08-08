import sqlite3

conn = sqlite3.connect("Lipaopao_db.db")
cursor = conn.cursor()

# Create Tbale Book
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Book(

    BookID PRIMARY KEY VARCHAR(10),
    TITLE TEXT VARCHAR(150) NOT NULL,                          
    Author TEXT VARCHAR(100) NOT NULL,           
    Genre TEXT VARCHAR(50),
    Copies Available INTEGER                      

)               

""")

# Create Table Member
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Member(
    MemberID PRIMARY KEY VARCHAR(10),
    FullName VARCHAR(100) NOT NULL,                          
    MembershipType VARCHAR(20),
    ContactNumber VARCHAR(15),           
    DateJoined DATE           


)
""")

# Create Table Borrowing
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Borrowing(
    BorrowID PRIMARY KEY VARCHAR(10),
    BookID FORIEGN KEY VARCHAR(10),           
    MemberID FOREIGN KEY VARCHAR(10),
    BorrowDate DATE NOT NULL,
    ReturnDate DATE,
    LateFee REAL                                            

)

""")
conn.commit()

cursor.execute("""
    INSERT INTO BOOK(BookID, Title, Author, Genre, CopiesAvailable)
    VALUES
        ("B001", "Database Systems", " Elmasri & Navathe" "Technology", 4),
        ("B002", "Clean Code Robert C.", Martin" "Technology", 2),
        ("B003", "Rich Dad Poor Dad Robert", "Kiyosaki", "Finance", 3)
        ("B004", "The Alchemist Paulo", "Coelho", "Fiction", 5)
        ("B005", "Sapiens Yuval Noah", "Harari", "History", 1)
""")

cursor.execute("""
    INSERT  INTO MEMBER(MemberID, FullName, MembershipType, ContactNumber, DateJoined)
    VALUES
        ("M001", "Juan Dela Cruz", "Student", "09171234567" 2024-06-15)
        ("M002", "Maria Santos", "Faculty", "09181234567", 2023-01-10)
        ("M003", "Pedro Reyes Student", "09201234567" 2024-08-20)
        ("M004", "Ana Lopez", "Regular", "09301234567", 2022-11-05)
        ("M005", "Carlo Mendoza", "Student", "09051234567", 2025-02-14)




""")


cursor.execute("""
    INSERT INTO MEMBER("BorrowID", "BookID", "MemberID", "BorrowDate", "ReturnDate", "LateFee")
    VALUES
               
        ("BR001", "B001", "M001", "2026-07-01", "2026-07-10", 0)
BR002 B002 M002 2026-07-05 NULL 0
BR003 B001 M003 2026-07-08 2026-07-20 15
BR004 B004 M001 2026-07-12 NULL 0
BR005 B003 M004 2026-06-20 2026-07-01 0


               
               
""")