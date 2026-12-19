import platform
import psutil

ram_bytes = psutil.virtual_memory().total
ram_gig = (ram_bytes//1073741824)
r_usage = psutil.virtual_memory().percent


print("=============")
print("Stark System online gogoli")
print("=============")
print(" ")
print(f"OS:{platform.system()} ")
print(f"OS Version : {platform.version()}") 
print(f"Python: {platform.python_version()}")
print(f"CPU : {platform.processor()}")
print(f"RAM :{ram_gig}" )
print(f"Ram Usage : {r_usage} %")
if r_usage > 80.00 :
    print("Warning: High Memory Usage")
else:
    print("Status: Normal")




