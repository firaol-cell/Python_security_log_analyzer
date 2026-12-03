with open("test.log","w") as file:
    file.write("Failed login for user admin from 192.168.1.10\n")
    file.write("Failed login for user root from 192.168.1.10\n")
    file.write("Successful login for user firaol from 192.168.1.20\n")
    file.write("Failed login for user test from 10.0.0.5\n")
    file.write("Failed login for user admin from 192.168.1.10\n")
    file.write("Failed login for user guest from 10.0.0.5\n")
    file.write("Failed login for user admin from 192.168.1.10\n")

    file.close()
