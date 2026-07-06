students={}
def cal_grade(avg):
 if avg>=90:
     return "A+"
 elif avg>=80:
     return "A"
 elif avg>=70:
     return "B"
 elif avg>=60:
     return "C"
 elif avg>=50:
     return "D"
 else:
     return "F"
def add_students():
  roll=input("enter roll no. ")
  if roll in students:
      print("already exists")
      return
  name=input("enter student name: ")
  marks=[]
  for i in range(3):
     mark=float(input(f"marks of subject{i+1}: "))
     marks.append(mark)
  total=sum(marks)
  avg=total/len(marks)
  grade=cal_grade(avg)
  students[roll]={
      "Name":name,
      "Marks":marks,
      "Total":total,
      "Avg":avg,
      "Grade":grade
    }
  print("successfully added student record")
def search_students():
  roll=input("roll no.:")
  if roll in students:
      s=students[roll]
      print("\n student details ")
      print("-------------------")
      print("roll no. :",roll)
      print("Name:",s["Name"])
      print("Marks:",s["Marks"])
      print("Total:",s["Total"])
      print("Avg:",round(s["Avg"],2))
      print("Grade:",s["Grade"])
  else:
      print("student not found")
def dis_students():
    if not students:
        print("no student record found")
        return
    print("\n all student records")
    print("-"*60)
    for roll,s in students.items():
      print("roll no. :",roll)
      print("Name:",s["Name"])
      print("Marks:",s["Marks"])
      print("Total:",s["Total"])
      print("Avg:",round(s["Avg"],2))
      print("Grade:",s["Grade"])
      print("-"*60)
while True:
    print("=======STUDENT RECORD MANAGEMENT SYSTEM=======")
    print("1.add student record")
    print("2.search student details")
    print("3.display all student records")
    print("4.exit")
    choice=input("enter your choice:")
    if choice=="1":
        add_students()
    elif choice=="2":
        search_students()
    elif choice=="3":
        dis_students()
    elif choice=="4":
        print("thankyou")
        break
    else:
        print("invalid")
    
        
    
    
      
        
      
  
  
 
