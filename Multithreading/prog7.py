import threading
def display_student(name,roll_number):
    print("Student name:",name)
    print("Student roll no:",roll_number)

t=threading.Thread(target=display_student,args=("Anisha",26))

t.start()
t.join()

print("Main thread completed")