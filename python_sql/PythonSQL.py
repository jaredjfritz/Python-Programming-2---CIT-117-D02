# Jared Fritz
# SQL in Python
#
# I liked that I got to incorperate knowledge from another class I took this semester, Database Systems and Security, and got
# to use it in Python. A cool crossover I didn't expect!
# 
# I struggled the most with getting the tables created in an efficient way. I could have written out the SQL query for
# each table on its own, but I challenged myself to make a system which did a bit more for you. It was the part of this
# project that took the longest.
#
# SQL joins work by comparing columns that hold the same value held by each table and conbines them into one column when
# displayed to the user.
#
# I learned 1. how to incorperate SQL into Python and 2. how to dynamically make SQL queries based on limited input!

import sqlite3

def main():

    dbConnectionJF = sqlite3.connect("retirement.db")
    dbCursorJF = dbConnectionJF.cursor()

    lNewTablesJF = [
            createTable(dbCursorJF, "Employee(EmployeeID,Name)"),
            createTable(dbCursorJF, "Pay(EmployeeID,Year,Earnings)"),
            createTable(dbCursorJF, "SocialSecurityMinimum(Year,Minimum)")
    ]

    for table in lNewTablesJF:
        if table == "":
            continue
        addDataToTable(dbCursorJF, table)

    displayResults(dbCursorJF)

    dbConnectionJF.commit()
    dbConnectionJF.close()


def createTable(dbCursorJF, sNewTableJF):

    try:
        dbCursorJF.execute("CREATE TABLE " + sNewTableJF)
    except sqlite3.OperationalError:
        sNewTableJF = ""

    return sNewTableJF


def loadDataFromFile(sFileNameJF):

    fileLoadedJF = open(sFileNameJF, "r")
    sDataJF = fileLoadedJF.read()
    fileLoadedJF.close()

    return sDataJF.split("\n")


def addDataToTable(dbCursorJF, sNewTableJF):
    sTableNameJF  = sNewTableJF.split("(")[0]
    lColumnNamesJF = sNewTableJF[len(sTableNameJF):].strip("()").split(",")
    lDataJF = loadDataFromFile(sTableNameJF + ".txt")

    for data in lDataJF:
        if data == "":
            continue

        lSplitDataJF = data.split(",")

        sCommandJF = "INSERT INTO " + sTableNameJF + "("
        for column in lColumnNamesJF:
            sCommandJF += column + ","
        sCommandJF += ") VALUES("
        for splitdata in lSplitDataJF:
            sCommandJF += "'" + splitdata + "',"
        sCommandJF += ");"
        sCommandJF = sCommandJF.replace(",)", ")")

        #print(sCommandJF)
        dbCursorJF.execute(sCommandJF)


def displayResults(dbCursorJF):
    dbCursorJF.execute("SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMinimum.Minimum FROM Employee INNER JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID INNER JOIN SocialSecurityMinimum ON SocialSecurityMinimum.Year = Pay.Year;")
    
    print(f"{'Employee Name':<15} {'Year':>15} {'Earnings':>15} {'Minimum':>15} {'Include':>15}")
    for row in dbCursorJF.fetchall():
        if row[0] == "Name":
            continue

        sIncludeJF = "No"
        if int(row[2]) >= int(row[3]):
            sIncludeJF = "Yes"

        print(f"{row[0]:<15} {row[1]:>15} {row[2]:>15} {row[3]:>15} {sIncludeJF:>15}")


main()