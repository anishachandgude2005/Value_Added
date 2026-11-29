import time
def greet1():
    print("Thread 1 starting")
    time.sleep(2)
    print("Thread 1 Completed")

def greet2():
    print("Thread 2 starting")
    time.sleep(2)
    print("Thread 2 Completed")
start_time=time.time()
greet1()
greet2()
end_time=time.time()
total_time=end_time-start_time
print("Total execution Time:",total_time,"seconds")