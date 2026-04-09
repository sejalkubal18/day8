# import sys
# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None

# class Linkedlist:
#     def __init__(self):
#         self.head = None
#         self.tail = None


#     def AddNode(self, value):
#         node = Node(value)
#         if self.head is None:
#             self.head = node
#             self.tail = node
#         else:
#             self.tail.next = node
#             self. tail = node


#     def display(self):
        
#         current = self.head  #temp pointing
#         if current is None:
#             print("Linked list is empty")
#             return
#         while current:
            
#             print("|", current.data, "|", end=" -> ")
#             current = current.next
        
#         print("None")
                
#     def AddAtbeginning(self, value) :
#         node = Node(value)
#         if self.head is None:
#             self.head = node
#             self.tail = node
#         else:
#             node.next = self.head
#             self.head = node   


#     def AddInBetween(self, value):
#         node = Node(value)
#         index=int(input("enter index number"))
#         if self.head is None:
#             self.head = node
#             self.tail = node
#         elif index == 0:
#             node.next=self.head
#             self.head=node
#         else:
#             temp=self.head 
#         for _ in range(index -1):
#             temp=temp.next
#         node.next=temp.next
#         temp.next=node



#     def AddAtEnd(self, value):
#         node = Node(value)
#         if self.head is None:
#             self.head = node
#             self.tail = node

#         else:
#             self.tail.next = node
#             self.tail = node    



# if __name__ == "__main__":
#     object = Linkedlist()

#     while True:
#         print("1.Add node in linked list: ")
#         print("2.Add node at beginning: ")
#         print("3.Add node in between: ")
#         print("4.Add node at end: ")
#         print("5.Display linked list: ")
#         print("6.Exit: ")

#         choice = int(input("enter your choice: "))

#         if choice == 1:
#             value = int(input("enter value here: "))
#             object.AddNode(value)
        

#         elif choice == 2:
#             value = int(input("enter value here: "))
#             object.AddAtbeginning(value)

#         elif choice == 3:
#             value = int(input("enter value here: "))
#             object.AddInBetween(value)

#         elif choice == 4:
#             value = int(input("enter value here"))
#             object.AddAtEnd(value)   

#         elif choice == 5: 
#             object.display()

#         else:
#             sys.exit()






# A = [0,0,2, 5, 0, 1]  
# while A[0] == 0: 
#     A.pop(0)
# print(A)




# import re
# count=0
# pattern = re.compile("function")

# macher = pattern.finditer("a function in python is defind by a def function in the array of function")
# for i in macher:
#     count+=1
#     print(i.start(),".....",i.end(),".....",i.group())
# print("the number of occurences:",count)



# import re
# count=0
# matcher = re.finditer("Hi","HiHiHiHi")

# # macher = pattern.finditer("a function in python is defind by a def function in the array of function")
# for i in macher:
#     count+=1
#     print(i.start(),".....",i.end(),".....",i.group())
# print("the number of occurences:",count)




# import re
# count=0
# matcher=re.finditer("Hi","HiHiHiHi")
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences:",count)



# import re 
# obj = input("enter any  charecter ")
# objmatch=re.finditer(obj,"a7b@k9z")

# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())




# import re
# a = input("enter string to  perform none operation ")
# mtch =re.match(a,"python is interresting language")
# print(mtch)
# if mtch!=None:
#     print("match found at beginning level..")
#     print(mtch.start(),"",mtch.end())
# else:
#     print("there is no match found at beginning level..")





# import re 
# a= input("enter string to perform match operation ")
# mtch = re.search (a,"python sss dynamic lannn")
# print(mtch)
# if mtch!=None:
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("there is no matching anywhere")


# import re
# a = input("enter string to  perform match operation: ")
# f=open('smk.txt','r')
# c=f.read()
# mtch=re.match(a,c)
# print(mtch)
# if mtch!=None:
#     print("match found at beginning level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no matching at beginning level")




# import re
# mtch=re.findall('[^a-zA-Z0-9]',"abch3hdh5bk72Q$&*")
# print(mtch)




#search()function
#if the match found anywhere in the string then it return object ellse it will return those

# import re
# obj=re.sub('[a-zA-Z]','X','2345 ABCD Fabc deff')
# print(obj)



#Subn()function
#It is as similar as sub() function only one thing is different that it also return number of replacements .
# this return in tupe where first elements is string and second one is number of replacements

# import re
# obj=re.subn('[1-7]','@','ab3gd6nkl7')
# print(obj)
# print("The string is=",obj[0])
# print("The number of replacement is=",obj[1])

# import re
# mo=input("Enter mobile number")
# obj=re.fullmatch(r"[6-9]\d{9}",mo)
# if obj!=None:
#     print("valid mobile number")
# else:
#     print("Invalid mobile number")


import re
s=input("Enter mail id:")
m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
if m!=None:
    print("Valid E-mail Id")
else:
    print("Invalid E-mail id")



import os,sys
fname=input("Enter file name:")
if os.path.isfile(fname):
     print("File exits:",fname)
     f=open(fname,"r")
else:
     print("File does not exits:",fname)
     sys.exit()
print("The content of file is:") 
data=f.read()
print(data)