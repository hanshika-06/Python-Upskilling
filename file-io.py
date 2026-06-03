#write to file

def write_file():
    file = open("text.txt","w")
    file.write("I'm hanshika varthini")
    file.close()
    print("Message written")
write_file()
 #open() function is used to open a file in python. 

#read from file
def read_f():
    try:
        file = open("text.txt","r")
        c = file.read()
        print(c)
    except FileNotFoundError:
        print("File not found")
read_f()