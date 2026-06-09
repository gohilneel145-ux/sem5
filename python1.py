import sqlite3
import csv
conn = sqlite3.connect('C:\exam\Medicin.db')

cursor = conn.cursor()

def insert():
    med_id = int(input("Enter your madicin id"))
    med_name = input("enter medicin name")
    qty = int(input("enter medicin Qty"))
    rate = int(input("enter medicin rate "))
    cursor.execute("insert into medicin1 values (?,?,?,?)",(med_id,med_name,qty,rate))
    conn.commit()

def create():
    table="create table if not exists medicin1 (med_id int,med_name varchar(50),qty int,rate int)"
    cursor.execute(table)

filename="medicin.csv"
fields=["med_id","med_name","qty","rate","total"]
def write_csv(conn):
    query="select * from medicin1"
    cursor = conn.cursor()
    data=cursor.execute(query)
    with open(filename,'w',newline='') as csvfile:

        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(fields)
        for row in data:
            print(str(row[0]) + "\t" + row[1] + "\t" +str( row[2]) + "\t" + str(row[3])+ "\t" + str(row[4]))
            csvwriter.writerow(row)
        
        
        

def display():
    data=cursor.execute("SELECT * FROM medicin1 where med_name like 'c%'")
    print("med_id" + "\t" + "med_name"+ "\t" +"qty" + "\t" + "rate")

    for row in data:
        print(str(row[0]) + "\t" + row[1] + "\t" +str( row[2]) + "\t" + str(row[3])+ "\t" + str(row[4]))

def alter():
    #table="alter table medicin1 add column total int"
    #cursor.execute(table)
    cursor.execute("update medicin1 set total=qty*rate")
    conn.commit()



ch=0
while ch!=4:
    print("1.Create and Insert Table")
    print("2.add colum")
    print("3.Display")
    print("4.write_csv")

    ch=int(input("enter your choice::"))
    if ch==1:
        create()
        insert()
        display()
    elif ch==2:
        alter()
    elif ch==3:
        display()
    elif ch==4:
        write_csv(conn)
        

    
    
