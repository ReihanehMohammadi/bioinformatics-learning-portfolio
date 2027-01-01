#By using "slicing",
#(1)print the even numbers the below tuple,
#(2)print the reverse order of the elemets
#(3)change the element 5 to 50.
tuple=(0,1,2,3,4,5,6,7,8,9,10,11)

#(1)
print(tuple[::2])
#(2)
print(tuple[::-1])
#(3)
my_list=list(tuple)
print(my_list)
my_list[5]=50
print(my_list)
