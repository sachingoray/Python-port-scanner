##  welcome to the source code of this Port scanner
## so her what we basically do is , we enter the any IP and the port number range.
## and after entering those ip and port-numbers, it will show the open ports on that IP which we gave.

import socket
import re
import time
## What is socket??
# -->> socket is a python module that gives you functions and classes to create network connections.
# python itself won't know how to surf on internet, but importing socket it will know, and re is like a toolbox 

ip_address_pattern = re.compile(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$")
port_pattern = re.compile("([0-9]+)-([0-9]+)")

# so this pattern is based on IPv4 IPs which wil let it now to the program, what formate the ip should be " (r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$") "
# same goes to  ports, "([0-9]+)-([0-9]+)")

port_min = 0
port_max = 65535
open_ports = []

#just defining the port what is the minimum and maximum numbers of port user will enter.


print(r"""
  _______
 / ____ 
| (___   ___ __ _ _ __  _ __   ___------  
\___ \ / __/ _` | '_ \| '_ \ / _ \ '__| 
____) | (_| (_| | | | | | | |  __/ |
|_____/ \___\__,_|_| |_|_| |_|\___|_|
""")
print("\n*********************************************************************************")
print("\n*                       Copyright of Sachin Shrestha, 2025                      *")
print("\n*                  https://www.linkedin.com/in/sachin-shrestha-989756181/       *")
print("\n*                  https://github.com/sachingoray                               *")
print("\n*                  https://www.youtube.com/@sachinshrestha_vlog5131             *")
print("\n*********************************************************************************")


## so above part is basically design of UI for this program, so that user will be familar


while True:
	ip_address = input("Please Enter your Ip address that you want to scan: ")
	if ip_address_pattern.fullmatch(ip_address):
		print(f"Perfect! Valid IP_address '{ip_address}',Your IP is scanning :)")
		break
	else:
		print("\n")
		print(f"Invalid Ip:'{ip_address}',Please Enter your IP in correct format i.e 192.xxx.xxx.xxx : ")
# so above condition is for ip_address which will be iputed by user and checks it,weather it is based on IPv4 format or not
print("\n")
while True:
	port_range = input("Please Enter your port range that you want to scan i.e (int)-(int):: ")
	port_valid = port_pattern.fullmatch(port_range.replace(" "," "))
	if port_valid:
		port_min = int(port_valid.group(1))
		port_max = int(port_valid.group(2))
		break
	else:
		print("\n")
		print(f"Invalid Port_range: 'port_range', Please Try Again! eg:(int)-(int):: ")

## to sum of the code above it is the code for port scanning
## so  the condition above is simlar as before, but not 100%.
## SO we start our condition applying while loop,and we ask user for the  input which is according to port_pattern and that is define already.
## then port is getting valided by comparing with the port_pattern and we use if condition as well.
## so the port_valid id valid then the port given by user will be grouped as .group(1) and .group(2) for port_min and port_max respectively.


## so now the thing  is to use socket API, which is do the basic scanning for the ports that is given
start_time = time.time()        #staring the timer
for port in range(port_min, port_max + 1):
	try:
		with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
			s.settimeout(0.5)
			s.connect((ip_address, port))
			open_ports.append(port)
	except:
		pass
end_time = time.time()      ##ending the timer


print("")
print("*********************************************************************************")
print("*********************************************************************************")
print("")

## prints results
if open_ports:
	for port in open_ports:
		print(f"port {port} is open on {ip_address}")
else:
		print(f"No available ports open on {ip_address}")

print(f"Scan Completed in {end_time - start_time:.2f} seconds")
print("*********************************************************************************")
print("")
print("THANK YOU FOR USING MY PORT SCANNER !")
print("Created by: Sachin Shrestha (2025)")
print("\nStay safe and happy scanning")
print("*********************************************************************************")


















