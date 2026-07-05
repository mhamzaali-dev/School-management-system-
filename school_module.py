import json
import os
class Student():
    def __init__(self,name,roll_no,Math_marks,Urdu_marks,cs_marks,Bio_marks):
       self.name=name
       self.roll_no = roll_no
       self.marks = {
            'math':Math_marks,
            'urdu':Urdu_marks,
            'cs':cs_marks,
            'bio':Bio_marks
       }
       self.attendance={

       }
     #json file object ko nii smajta is lia hama phela object ko dictionry ma convert karna hota hai
    def to_dict(self):
         return{
              'name': self.name,
              'roll_no':self.roll_no,
              'marks':self.marks,
              'attendance':self.attendance

         }
    @classmethod   # docrator method implement 
    def from_dict(cls,data):
         #data is a dictionary
          student= cls(data['name'],data['roll_no'],
                      data['marks']['math'],
                      data['marks']['urdu'],
                      data['marks']['cs'],
                      data['marks']['bio'])
          student.attendance=data['attendance']
          return student
    # data save karna : 
    def display(self):
        print(f"Student name: {self.name}")
        print(f"Student roll no: {self.roll_no}")
        print(f"Student marks in math: {self.marks["math"]}")
        print(f"Student marks in urdu: {self.marks["urdu"]}")
        print(f"Student marks in cs: {self.marks["cs"]}")
        print(f"Student marks in bio: {self.marks["bio"]}")
        results=self.calculation()
        print("\n--- Marks ---")
        print(f"Math result:{results['math']}")
        print(f"Urdu mresult: {results['urdu']}")
        print(f"Cs result : {results['cs']}")
        print(f"Bio results: {results['bio']}")
        print(f"overall result: {results['overall']}")


  
     # Total calculation 

        total = self.marks['math']+self.marks['urdu']+self.marks['cs']+self.marks['bio']
        print(f"Total marks is:{total}")

#attendence system and percentage calsulation 
#ine 1 (Attendance Display): Loop chalata hai har date par, agar status 'P' hai to "Present ✅" print karo, warna "Absent ❌" print karo.
#linne 2 (Percentage Calculation): Total days count karo, present days count karo, phir formula (present/total)*100 se percentage nikaal kar print karo.
        
        print("\n--- Attendance ---")

        if not self.attendance:
             print("attendance record not found")
             for date,status in self.attendance.items():
                  if status=='P':
                       status_text="present"
                       print(f'{date}:{status_text}')
                  else:
                       status_text='absent'
                       print(f"{date}:{status_text}")
     #calculating percentage 
        total_days=len(self.attendance)
        present_days=0
        for status in self.attendance.values():
             if status=='P':
                  present_days += 1
               
        absent_days= total_days - present_days
        if total_days >0:
         percentage=(present_days/total_days)*100
         print(f"\nTotal Days:{total_days}:present_days:{present_days}:absent_days:{absent_days}")
         print(f"Attendance percentage:{percentage:.2f}%")
        else:
             print("NO attendance record to cculate percentage:")
     # Calculation method
def calculation(self):
         math_marks=self.marks['math']
         urdu_marks=self.marks['urdu']
         cs_marks=self.marks['cs']
         bio_marks=self.marks['bio']

         math_result = ""
         urdu_result= ""
         cs_result=""
         bio_result=""
         overall_result=""
         if math_marks>=50:
              math_result = "pass"
         else:
              math_result ="Fail"
         if urdu_marks >=50:
              urdu_result="pass"
         else:
              urdu_result="Fail"
         if cs_marks >= 50:
                   cs_result="pass"
         else:
              cs_result= "pass"
         if bio_marks >= 50:
              bio_result="pass"
         else:
             bio_result= "Fail"

         if (math_result =="pass" and urdu_result=="pass" and cs_result=="pass" and bio_result=="pass" ):
              overall_result= "pass" 
         else:
              overall_result= "Fail"

         return {
            'math':math_result,
             'urdu':urdu_result,
             'cs':cs_result,
             'bio':bio_result,
             'overall':overall_result
         }
  
students=[

]
def add_student():
       print("\n ............ Add new students ............... ")
       name = get_valid_name()
       roll_no =get_valid_roll_no()
       print("\n Add marks")
       math_marks = get_valid_marks("math")
       cs_marks = get_valid_marks("cs")
       urdu_marks = get_valid_marks("urdu")
       bio_marks= get_valid_marks("bio")
       obj=Student(name,roll_no,math_marks,cs_marks,urdu_marks,bio_marks)     
       #create an object to add students in a list 
       students.append(obj)
       print(f"\n  student {name}  add successfully")


def remove_student():
        roll_no =input("Enter student roll:")

        for student in students:
            if student.roll_no==roll_no:
                students.remove(student)
                print("students removed succesfully:")
                return
        print("students not found")
def student_report():
     roll_no=input("Enter student roll:")
     name =input("Enter student name:")
    # print(">>>>>>>>>.....................................>>>>>>>")
     for student in students:
          if student.roll_no == roll_no and student.name == name:
               print(">>>>>>>>>.....................................>>>>>>>")
               student.display()

          else:
               print("student not found")
               return
print("Student not found")

def view_student():
        if len(students)==0:   # student ko add he na kiya ho to students find hii nii hoga
            print("student not found")
            return
        for student in students:
            student.display()
            print("-" * 30) #make seperation its clearly readability
                   
        
def menu():
   while True:
     print("\n ............ School Managment system..................")
     print("1.Add student")
     print("2.remove student")
     print("3.search student")
     print("4.view all student")
     print("5.update marks")
     print("6.marks attendnce")
     print("7.student report[Effective for one student]")
     print("8.statistics")
     print("9.Topper_student")
     print("10.Exit")
     print("="*40)

     choice= input("Enter your choice(1-7):")
     if choice=='1':
          add_student()
     elif choice=='2':
          remove_student()
     elif choice=='3':
          search_roll_num()
     elif choice=='4':
          view_student()
         # print("upadte marks features coming soon")
     elif choice== '5':
           update_marks()
          #print("marks attendence features coming soon ")
          
     elif choice=="6":
           mark_attendence()

     elif choice=="7":
          student_report()

     elif choice=="8":
          #print("features coming soon")
          class_average()
     elif choice=='9':
          topper_student()
     elif choice=='10':
          print("Goodbye")
          break
     else:
          print("Invalid inputs.plz enter a valid input")


students = []


def save_data():
    all_data = []
    for student in students:
        all_data.append(student.to_dict())
    
    with open('student.json', 'w') as file:
        json.dump(all_data, file, indent=4)
    print("Data saved successfully!")


def load_data():
    if not os.path.exists('student.json'):
        return []
    
    with open('student.json', 'r') as file:
        all_data = json.load(file)
    
    students_list = []
    for data in all_data:
        stu = Student.from_dict(data)
        students_list.append(stu)
    
    print(f"Loaded {len(students_list)} students")
    return students_list
     
# check marks validation
def get_valid_marks(subject_name):
     while True:
      try:
       subject_marks=int(input(f"Enter subject marks {subject_name} between (01-100):"))
       if subject_marks <= 0:
            print("Plz enter subject marks correct,sub_marks can't be nagetive")
       elif subject_marks >= 100:
            print("sub_marks can't be grater than 100:")
       else:
            return subject_marks
            
      except ValueError:
           print("plz enter valid number: ")

# roll number check validation
def get_valid_roll_no(): 
     while True:
          
               roll_no= input("Enter student roll_no:")
               if roll_no=="":
                    print("roll number can't be empty:try again.")
                    continue
               existing_rolls = [ student.roll_no for student in students]
               print(f"exixting roll number is {existing_rolls}")
               duplicate=False
               for student in students:
                  if student.roll_no == roll_no:
                      duplicate=True
                      break
               if duplicate:
                      print(f"roll number is already exixrt {roll_no}: try again")
               else:
                      return roll_no
                 
# Name check validation
def get_valid_name():
     while True:
          name=input("Enter student name:")
          if name=="":
               print("student name can't be empty:try again")
          elif name.isdigit():
               print("Name can't be only numbers: try agin")
          else:
               return name
def update_marks():
     roll_no = input("Enter Roll NO:")
     for student in students:
          if roll_no==student.roll_no:

               print("Which subject is to chose:")
               print("1.Math")
               print("2.Urdu")
               print("3.CS")
               print("4.bio")

               subj_choice=input("Enter your choice which subject marks is update(1_4):")
               if subj_choice=='1':
                    print(f"Curent marks of Math {student.marks['math']}")
            #                            ↑          ↑        ↑
            #                        student ka  marks    'math' key
            #                        object      dictionary ki value
                    new_marks= get_valid_marks('math')
                    student.marks['math'] =  new_marks
                    print(f"update marks successfully : {student.marks['math']}")

               elif subj_choice =='2':
                    print(f"Curent marks of urdu :{student.marks['urdu']} ")
                    new_marks=get_valid_marks('urdu')
                    student.marks['urdu'] = new_marks
                    print(f'update marks successfully :{student.marks['urdu']}')

               elif subj_choice =='3':
                    print(f'Curent marks of CS:{student.marks['cs']}')
                    new_marks=get_valid_marks('cs')
                    student.marks['cs'] = new_marks
                    print(f'update marks successfully :{student.marks['cs']}')
               elif subj_choice =='4':
                    print(f"curent marks of bio:{student.marks['bio']}")
                    new_marks=get_valid_marks('bio')
                    student.marks['bio'] = new_marks
                    print(f"update marks successfully :{student.marks['bio']}")
                    return
               else:
                    print("plz valid corect choice ")

def mark_attendence():
    roll_no = input("Enter roll number: ")  
    date = input("Enter date (DD/MM/YY): ")
    status = input("Enter status (P for Present, A for Absent): ").upper()
    
    for student in students:
        if student.roll_no == roll_no:
            if status not in ['P', 'A']:
                print("Invalid status! Use P or A")
                return
            
            student.attendance[date] = status
            
            print("\n........... Attendance Record ..........")
            print(f'Student name: {student.name}')
            print(f"Student roll number: {student.roll_no}")
            print(f"Date: {date}")
            print(f"Status: {'Present' if status == 'P' else 'Absent'}")
            return  
    
    print("Student not found!") 

# search student by roll number  # search student by roll number  
def search_roll_num():
  roll_no=input("Enter student roll number:")
  for student in students:
     if roll_no==student.roll_no:
          print("..........student found.........")
          print(f"student name is:{student.name} ")
          print(f"student roll number:{student.roll_no}")
          print(f"math:{student.marks['math']}")
          print(f"urdu:{student.marks['urdu']}")
          print(f"cs:{student.marks['cs']}")
          print(f"bio:{student.marks['bio']}")
     else:

          print("student not found ")

def class_average():
     if len(students)==0:
       print("NO student  record found")
     else:
      total_subect_marks=0
      total_math=0
      total_urdu=0
      total_cs=0
      total_bio=0
      for student in students:
       #
       math_marks=student.marks['math']
       urdu_marks=student.marks['urdu']
       cs_marks=student.marks['cs']
       bio_marks=student.marks['bio']
       #student total 
       student_total = math_marks+urdu_marks+cs_marks+bio_marks
     # student total 
       total_math=total_math+math_marks
       total_urdu=total_urdu+urdu_marks
       total_cs=total_cs+cs_marks
       total_bio=total_bio+bio_marks
       total_subect_marks=total_subect_marks+student_total

       #average student 
     total_student=len(students)
     overall_avg=total_subect_marks/total_student
     math_avg=total_math/total_student
     urdu_avg=total_urdu/total_student
     cs_avg=total_cs/total_student
     bio_avg=total_bio/total_student
     print(f"overall Average:{overall_avg:.2f}")
     print(f"Math Average:{math_avg:.2f}")
     print(f"urdu Average:{urdu_avg:.2f}")
     print(f"cs Average:{cs_avg:.2f}")
     print(f"bio Average:{bio_avg:.2f}")

def topper_student():
     high_marks=0
     topper_list=[

     ]
     for student in students:
          #calculate student total
          math_marks=student.marks['math']
          urdu_marks=student.marks['urdu']
          cs_marks=student.marks['cs']
          bio_marks=student.marks['bio']
          student_total=math_marks+urdu_marks+cs_marks+bio_marks
          #comapre
          if student_total>high_marks:
           high_marks=student_total
           topper_list=[student.name]
          elif student_total==high_marks:
           topper_list.append(student.name)

     print(f"topper(s):{topper_list} with {high_marks}")

def pass_student():

     pass
#def subject_wise_toppers():
   #  pass




students=load_data()
menu()
save_data()



     





     
