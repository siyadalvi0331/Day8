# n, m = map(int, input().split())
# matrix = [list(map(int, input().split())) for _ in range(n)]
# result = [max(row) for row in matrix]
# print(*result)


# import sys
# class Node:
#     def __init__(self,data):
#         self.data= data
#         self.next =None

# class Linkedlist:
#     def __init__(self):
#          self.head = None
#          self.tail =None  
           
#     def addNode(self,value):
#         node = Node(value)
#         if self.head is None:
#             self.head= node
#             self.tail= node
#         else:
#             self.tail.next =node
#             self.tail =node

#     def displayNode(self):
#         print("------------------------------------------------------")
#         while self.head is not None :
#               print(self.head.data,'|',self.head.next,'|','->',end=' ')
#               self.head =self.head.next
#         print("------------------------------------------------------")

#     def addNodeBeginning(self,value):
#         node = Node(value)
#         if self.head is None:
#             self.head =node
#             self.tail =node
#         else:
#             node.next =self.head
#             self.head = node
    
#     def addNodeBetween(self,index,value):
#         node = Node(value)
#         self.head =node
#         self.tail =node
 

# if __name__ =='__main__':
#     object = Linkedlist()  

# #Menu Driven option:
# while True:
#     print('1.Add Node Linkedlist :')
#     print('2.Add Node Begining :')
#     print('3.Add Node Betweeen :')
#     print('4.Add Node End :')
#     print('5.Display linked list :')
#     print('6.Exit :')
    
#     ch = int(input('Enter your choice:'))
#     if ch ==1:
#        value = int(input('Enter value for node:'))
#        object.addNode(value)
#        print('Node add sucessfuly in single Likedlist ')
#     elif ch ==2:
#         value =int(input("Enter a value of Beginning:"))
#         object.addNodeBeginning(value)
#     elif ch ==3:
#         value = int(input("Enter value and add node in Between:"))
#         index = int(input("Enter position after that you have to insert:"))
#         object.addNodeBetween(index,value)
#         print("Node added sucessfully in Between:")
#     elif ch ==4:
#         value = int(input("Enter value for node in End:"))

#     elif ch ==5:
#         object.displayNode()
#     elif ch ==6:
#         sys.exit()



# def remove_leading_zeros(lst):
#     i = 0
    
#     # Step 1: remove leading zeros
#     while i < len(lst) and lst[i] == 0:
#         i += 1
    
#     result = lst[i:]
    
#     final = []
#     for num in result:
#         if not final or final[-1] != num:
#             final.append(num)
    
#     return final

# input_list = [0,1,1,2,0,3,0,0,4]
# print(remove_leading_zeros(input_list))


# regularexp
# import re
# count=0
# pattern=re.compile("function")
# #print(pattern)
# matcher=pattern.finditer("A function in python is deffined by a def st")
# #print(matcher)
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.group())
# print("the number of accurrances:,count")


# import re
# count=0
# matcher=re.finditer("hi","hihihihi")
# #print(matcher)
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"..."i.group())
# print("the number of accurrances:,count")



# import re
# obj=input("enter any chracter")
# objmatch=re.fibditer(obj,"a7b @k9z")
# print(objmatch)
# for match in objmatch:
#     print(match.start(),"...",i.end(),"..."i.group())


# import re
# a=input("enter string to perform match operation")
# mtch=re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ", mtch.end())
# else:
#     print("full match not found")


# import re
# a=input("enter string to perform match operation:")
# mtch=re.search(a,"python sss dynamic lannn")
# print(mtch)
# if mtch!=None:
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("there is no matching anywhere")


# import re
# a=input("enter string to perform match operation:")
# f=open('myfile.txt','r')
# c=f.read()
# mtch=re.match(a,c)
# print(mtch)
# if mtch!=None:
#     print("match found at begining level")
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("there is no matching at begining level")

# import re
# mtch=re.findall('[0-9]',"abch3hdh5bk7zQ$&*")
# print(mtch)

# sub()
# this function perform substitution or replacement 
# re.sub(expression,replacement,string)here every match pattern will be replaced 

# import re
# obj=re.sub('[a-zA-Z]','*','2345 ABCD Fabc deff')
# print(obj)


# subn()it is a similar as sub()function only one thing is different that is also return number of replacement.these return is tuple where first element is string and second one is number of replacement.


# import re
# mo = input("Enter number: ")
# obj = re.fullmatch("\d+", mo)   # only digits allowed
# if obj != None:
#     print("Valid number")
# else:
#     print("Invalid number")


#import re
# s= input("Enter Mail id: ")
# m= re.fullmatch("\w[a-zA-z0-9_.]*@gmail[.]com", s)   # only digits allowed

# if m!= None:
#     print("Valid Email id")
# else:
#     print("Invalid Email id")


import os,sys
fname=input("enter file name:")
if os.path.isfile(fname):
    print("file exits:",fname)
    f=open(fname,"r")
else:
    print("file does not exits:",fname)
    sys.exit(0)
print("the content of file is:")
data=f.read()
print(data)





