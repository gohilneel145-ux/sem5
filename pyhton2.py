import csv
import pandas as pd
import matplotlib.pyplot as plt


filename="C:\exam\stud_data.csv"
def insert():
    fields=['studid','studname','sub1','sub2','sub3','total']
    with open(filename, 'w') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(fields)
        n=int(input("how many data"))
        for x in range(1,n+1):
            studid=input("Enter student id")
            studName=input("Enter Name")
            sub1=input("Enter Sub1")
            sub2=input("Enter Sub2")
            sub3=input("Enter Sub3")
            total=int(sub1)+int (sub2)+int (sub3)
            rows=[studid, studName, sub1, sub2, sub3, total]
            csvwriter.writerow(rows)

def display():
    fields = []
    rows = []
    Icnt=1
    with open(filename,'r') as csvfile:
        csvreader = csv.reader(csvfile)
        fields = next(csvreader)
        print(fields[0],"\t",fields[1],"\t",fields[2],"\t",fields[3],"\t",fields[4],"\t",fields[5])

        for row in csvreader:
            if len(row)>0:
                print(row[0],"\t",row[1],"\t",row[2],"\t",row[3],"\t",row[4],"\t",row[5])
                Icnt+=1
        print("total no. of rows:",Icnt)

def chart():

    df=pd.read_csv(filename)
    print(df)
    plt.title("student wise percentage")
    plt.xlabel("studname")
    plt.ylabel("total")

    plt.bar(df["studname"],df["total"],color = "blue",label=df["studname"])
    plt.legend()
    plt.show()



ch=0
while ch!=3:
    print("1.insert")
    print("2.display")
    print("3.chart")

    ch=int(input("enter your choice::"))
    if ch==1:
        insert()
    elif ch==2:
        display()
    elif ch==3:
        chart()
    
    




        
            
