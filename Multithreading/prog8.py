import threading
import time

def download_file():
    print("Thread 1 starting")
    time.sleep(4)
    print("Thread 1 Completed")

def send_emails():
    print("Thread 2 starting")
    time.sleep(2)
    print("Thread 2 Completed")

def generate_report():
    print("Thread 3 starting")
    time.sleep(5)
    print("Thread 3 Completed")

t1=threading.Thread(target=download_file)
t2=threading.Thread(target=send_emails)
t3=threading.Thread(target=generate_report)
start_time=time.time()
t1.start()
t2.start()
t3.start()


t1.join()
t2.join()
t3.join()

end_time=time.time()
total_time=end_time-start_time
print("Total execution Time:",total_time,"seconds")

print("Main thread completed")