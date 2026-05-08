#print("this is python class")
#print("this is \"python\" class")
#print("this is \tpython class")
#print("this is \npython class")
# print("this is "python" class")
#print("this is 'python' class")
#text="python"
#print(text[0:3])
text="python is a easy language"
#print(text[0:9:2])
#print(text[0:7:1])
#print(text[1:11])
#print(text[::])
#print(text[2: :])
#print(text[:8:])
#print(text[12:1:-1])
x="Avd"
y="Institute"
z="for"
w="Data engineering"
#print(x+""+y+''+z+""+w)
#print(x+" "+y+' '+z+" "+w)
#print(x,y,z,w,sep=" ")
institute="Avd  "
#print(institute * 20,sep=" ")
#print(len(institute))
#print(len("avd"))
#print("py" in "python")
#print("error" not in "of you learn oython")
student_name="rahul"
institute+"avd"
#print("the name of the student is %s" %student_name)
#print("the name of the student is %s then he is studying at %s" %(student_name,institute))
#print("the name of the student is {0} then he is studying at {0}". format (student_name,institute))
#print(F"the name of the student is {student_name} then he is studying at {institute}")
#text="This the tl session and \n we are studying python \n please concentrate"
#print(text)
text="python is a easy language"
#print(text.upper())
#print(text.lower())
#print(text.capitalize())
#print(text.title())
#user_id="  $$$!!@@#rahul_123$$$$$$"
#print(user_id.strip(' $!@#'))
text="   python    "
#print(len(text))
#print(len(text.rstrip()))
#print(len(text.lstrip()))
#text="Python is a easy language"
#print(text.split())
#text="name | roll | subject | marks"
#print(text.split('|'))
#text="name | roll |subject $ mark $ fees"
#print(text.split('|$'))
import re
text="name | roll | subject & mark & fees & father_name"
print(re.split(r'[|&]', text))