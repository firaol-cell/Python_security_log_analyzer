import re
from datetime import datetime

ip_counts = {}

ip_pattern = r"\d+\.\d+\.\d+\.\d+"
user_pattern = r"user (\w+)"

try:
    with open("test.log", "r") as file:

        for line in file:

            if "Failed login" in line:

                # Extract IP address

                ip = re.findall(ip_pattern, line)

                # Extract username
                username = re.findall(user_pattern, line)

                # Store the IP in a variable
                ip = ip[0]

                # TODO: Count failed attempts per IP
                if ip in ip_counts:
                    ip_counts[ip] +=1
                else:
                    ip_counts[ip] = 1

                      

                # TODO: Print username and IP
               
                print("Failed login:",username[0],"|","ip:",ip)

except FileNotFoundError:
    print("Log file not found!")

# TODO: Display IP counts
print("\n----ip summary----")
for ip,count in ip_counts.items():
    print(ip,count)

print("\n----security alert----")

for ip,count in ip_counts.items():   
    if count >=3:
        print("Warning:",ip,"has",count,"attempts") 
        

with open("security_report.txt", "w") as report:
    report.write("===== SECURITY ANALYSIS REPORT =====\n")
    report.write(f"Generated: {datetime.now()}\n\n")
    report.write("---- IP ADDRESS SUMMARY ----\n")
    for ip, count in ip_counts.items():
      report.write(f"{ip}: {count} failed attempts\n")
    report.write("\n---- SUSPICIOUS ACTIVITY ----\n")
    suspicious_found = False 

    for ip, count in ip_counts.items():

     if count >= 3:
        report.write(
            f"ALERT: {ip} made {count} failed attempts\n"
        )
        suspicious_found = True
    if not suspicious_found:
     
     report.write("No suspicious activity detected.\n") 
print("\n security report generated successfully!")         
        




