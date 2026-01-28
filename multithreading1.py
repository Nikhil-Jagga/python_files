#multi threading
# Threading is a technique where a program can run multiple operations (tasks)
# concurrently (at the same time) using threads.

#     A thread is the smallest unit of a program that can be executed independently.

#     Python has a built-in module called threading to work with threads.

#     A thread shares the same memory space as other threads in the same process


# Multithreading is the process of running multiple threads at the same time within 
# the same program.




#import time
#def squares(numbers):
#    print(f"square numbers.")
#    for i in numbers:
#        print(f"square of {i} {i**2}")
#        time.sleep(0.2)
#initail_time = time.time()
#list_1 = [1,2,3,4,5]
#squares(list_1)
#print(f"time taken {time.time()-initail_time}")


#def cubes(numbers):
#    print(f"cube numbers.")
#    for i in numbers:
#        print(f"cubes of {i} {i**3}")
#        time.sleep(0.2)
#initail_time = time.time()       
#list_1 = [1,2,3,4,5]
#cubes(list_1)
#print(f"time taken {time.time()-initail_time}")




import threading
import time
def squares(numbers):
    print(f"square numbers.")
    for i in numbers:
        print(f"square of {i} {i**2}")
        time.sleep(0.2)
def cubes(numbers):
    print(f"cube numbers.")
    for i in numbers:
        print(f"cubes of {i} {i**3}")
        time.sleep(0.2)
initail_time = time.time()       
list_1 = [1,2,3,4,5]
t1 = threading.Thread(target=squares,args=(list_1,))
t2 = threading.Thread(target=cubes,args=(list_1,))
t1.start()
t2.start()
t1.join()
t2.join()
print(f"Time taken {time.time()-initail_time}")
print(f"Time taken {time.time()-initail_time}")



#start():method starts a thread by calling the run method.
#join([time]):waits for threads to terminate.



