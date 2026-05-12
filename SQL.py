# Name: Jason Jones
# Assignment: SQL and Python
#The part I struggles with was keeping track of how the tables relate to each other and making sure the JOIN worked correctly
#DDL statements are used to define the structure of the database, like creating tables. DML are used to work with the data inside these table.
#A JOIN connects rows from different tables based on matching values.
#I learned how to load data from text files into a SQLite databse and avoid inserting duplicates.
#I learned how SQL JOINs can combine information from multiple tables into one result.


import sqlite3
import csv

# File names for the database and the three input files
sDBName = "retirement.db"
sEmployeeFile = "Employee.txt"
sPayFile = "Pay.txt"
sMinFile = "SocialSecurityMinimum.txt"

# Creates the three tables if they don't already exist
def createTables(conn):
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            EmployeeID INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Pay (
            EmployeeID INTEGER NOT NULL,
            Year INTEGER NOT NULL,
            Earnings REAL NOT NULL,
            FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS SocialSecurityMin (
            Year INTEGER PRIMARY KEY,
            Minimum REAL NOT NULL
        )
    """)

    conn.commit()

# Checks if a table already has data so we don't insert duplicates
def tableEmpty(conn, tableName):
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {tableName}")
    return cur.fetchone()[0] == 0

# Loads employee data from the text file
def loadEmployee(conn, filename):
    if not tableEmpty(conn, "Employee"):
        return

    cur = conn.cursor()
    with open(filename, newline="") as f:
        reader = csv.reader(f)
        next(reader)  # skip header

        for row in reader:
            iEmpID = int(row[0])
            sName = row[1]
            cur.execute("INSERT INTO Employee (EmployeeID, Name) VALUES (?, ?)",
                        (iEmpID, sName))

    conn.commit()

# Loads pay data from the text file
def loadPay(conn, filename):
    if not tableEmpty(conn, "Pay"):
        return

    cur = conn.cursor()
    with open(filename, newline="") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            iEmpID = int(row[0])
            iYear = int(row[1])
            fEarnings = float(row[2])
            cur.execute("INSERT INTO Pay (EmployeeID, Year, Earnings) VALUES (?, ?, ?)",
                        (iEmpID, iYear, fEarnings))

    conn.commit()

# Loads minimum earnings data from the text file
def loadMinimums(conn, filename):
    if not tableEmpty(conn, "SocialSecurityMin"):
        return

    cur = conn.cursor()
    with open(filename, newline="") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            iYear = int(row[0])
            fMin = float(row[1])
            cur.execute("INSERT INTO SocialSecurityMin (Year, Minimum) VALUES (?, ?)",
                        (iYear, fMin))

    conn.commit()

# Runs the JOIN and prints the final formatted report
def printReport(conn):
    cur = conn.cursor()

    cur.execute("""
        SELECT e.Name, p.Year, p.Earnings, s.Minimum
        FROM Employee e
        INNER JOIN Pay p ON e.EmployeeID = p.EmployeeID
        INNER JOIN SocialSecurityMin s ON p.Year = s.Year
        ORDER BY e.Name ASC, p.Year ASC
    """)

    rows = cur.fetchall()

    print(f"{'Employee Name':<16} {'Year':<6} {'Earnings':>10} {'Minimum':>10} {'Include':>8}")

    for sName, iYear, fEarnings, fMin in rows:
        sInclude = "Yes" if fEarnings >= fMin else "No"
        print(f"{sName:<16} {iYear:<6} {fEarnings:10.2f} {fMin:10.2f} {sInclude:>8}")

# Main program: builds tables, loads data, prints report
def main():
    conn = sqlite3.connect(sDBName)

    try:
        createTables(conn)
        loadEmployee(conn, sEmployeeFile)
        loadPay(conn, sPayFile)
        loadMinimums(conn, sMinFile)
        printReport(conn)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
