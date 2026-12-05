print("Missing card programm completely random")

import random

max_num_from_user=int(input("Type a number :"))
list_of_nums=[] #initially empty
i=1
while i <= max_num_from_user:
    list_of_nums.append(i) #Filling of list upto specified number
    i += 1

init_sum=sum(list_of_nums)


index=random.randint(1,max_num_from_user)
list_of_nums.pop(index-1)
final_sum=sum(list_of_nums)

missing_number=(init_sum-final_sum)
print("The Missing Number From 1 to",max_num_from_user,"is:",missing_number)