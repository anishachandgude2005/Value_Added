#here main thread
import time
import threading

def greet():
    time.sleep(2)
    print("hello from the thread1")
    

def greet1():
    time.sleep(5)
    print("hello from the thread2")

def greet2():
    print("hello from the thread3")
t1=threading.Thread(target=greet)
t2=threading.Thread(target=greet1)
t3=threading.Thread(target=greet2)
t1.start()
t2.start()
t3.start()
t1.join()    #wait to main thread for thread before program ended
print("main program Ended")