import threading
def greet(name,age):
    print("Hello",name)
    print("Hello",age)
t1=threading.Thread(target=greet, args=(12,"arav",))
t1.start()
t1.join()  
