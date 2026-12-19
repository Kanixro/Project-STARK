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
if r_usage < 60:
    print("Status : Normal")

elif 60 <= r_usage < 80:
    print("Status : Warning")

elif 80 <= r_usage <= 100:
    print("Status : Critical")




