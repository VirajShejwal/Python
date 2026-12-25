import platform
import psutil 

print("Processor :",platform.processor)
print("Architecture :",platform.machine)

print("PhysicalCores",psutil.cpu_count(logical=False))
print("LogicalCores",psutil.cpu_count(logical=True))



