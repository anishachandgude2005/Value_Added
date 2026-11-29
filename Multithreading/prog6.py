import threading
import time
def greet1():
    print("Thread 1 starting")
    time.sleep(2)
    print("Thread 1 Completed")

def greet2():
    print("Thread 2 starting")
    time.sleep(2)
    print("Thread 2 Completed")

t1=threading.Thread(target=greet1)
t2=threading.Thread(target=greet2)

start_time=time.time()
t1.start()
t2.start()

t1.join()
t2.join()
end_time=time.time()
total_time=end_time-start_time
print("Total execution Time:",total_time,"seconds")