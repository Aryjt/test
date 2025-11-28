import time

def measure_time(func):
   def wrapper(arr):
       start = time.time()
       result = func(arr)
       end = time.time()
       print(f"{func.__name__} sorted for {end - start:.6f} secs")
       print(round(end-start / 5000), 6)
       return result
   return wrapper