#list_1 = []
#print(list_1)
#print(type(list_1))



#list_3 = list()
#print(list_3)
#print(type(list_3))


# postive indexing
#my_list =[10,20,30,40,50]
#print(my_list[4])
#print(my_list[3])
#print(my_list[0])


# negative indexing
#my_list =[10,20,30,40,50]
#print(my_list[-1])
#print(my_list[3])
#print(my_list[-3])

# syntax
#  seq[s.s.s]

#my_list = [10,20,30,40,50,60,70]
#print(my_list[2:5])
#print(my_list[0:2])
#print(my_list[0:8])
#print(my_list[0:3])
#print(my_list[::2])
#print(my_list[::4])

# postive and negative indexing sum
#my_list = [10,20,30,40,50,60,70,80]
#print(my_list[4:7])
#print(my_list[-4:-1])
#print(my_list[2:5])
#print(my_list[-6:-3])
#print(my_list[-8:])


# backward slicing

#my_list = [10,20,30,40,50,60,70,80]
#print(my_list[::-3])



#nested list

#matrix = [[1,2,3],[4,5,6],[7,8,9]]
#print(matrix[1][1])
#print(matrix[0][2])
#print(matrix[2][0])
#print(matrix[0][1])

###########################################

# numbers.append
#numbers = [3,1,4,1,5,9,2,6,5]
#print(numbers)
#numbers.append([3,4,5,6,7])
#print(numbers)

#number.extend
#numbers = [3,1,4,1,5,9,2,6,5]
#print(numbers)
#numbers.extend(["nikhil",3,5,88])
#print(numbers)

#numbers.copy() # it stores the data from the value
#numbers = [3,1,4,1,5,9,2,6,5]
#print(f"original data {numbers}")
#sample = numbers.copy() 
#print(f"sampledata{sample}")
#sample.append("sampledata")
#print(sample) 
#print(f"original data {numbers}")


# numbers.clear() # removes all the elements from the list
#numbers = [3,1,4,1,5,9,2,6,5]
#numbers.clear()
#print(numbers)


# numbers.count()
#numbers = [3,1,4,1,5,9,2,6,5]
#print(numbers.count(5))


#numbers.index()
#numbers = [3,1,4,1,5,9,2,6,5]
#numbers.index(2)
#print(numbers.index(2))

#numbers.remove()
#numbers = [3,1,4,1,5,9,2,6,5,5,55,5,5,5,5,5]
#numbers.remove(4)
#print(numbers)


#numbers = [11,22,33,44]
#print(numbers)
#numbers.remove(22)
#print(numbers)

#numbers.pop()
#numbers = [3,1,4,1,5,9,2,6,5,5,55,5,5,5,5,5]
#obj = numbers.pop(5)
#print(numbers)
#print(obj)

#numbers.insert
#numbers = [3,1,4,1,5,9,2,6,5,5,55,5,5,5,5,5]
#numbers.insert(5,"nikhil")
#print(numbers)

#numbers.reverse()
#numbers = [3,1,4,1,5,9,2,6,5,5,55,5,5,5,5,5]
#numbers.reverse()
#print(numbers)
#print(numbers[::-1]

#numbers.sort()
#numbers = [3,1,4,1,5,9,2,6,5,5,55,5,5,5,5,5]
#numbers.sort() # ascending order
#numbers.sort(reverse=True) # descending order
#print(numbers)

# 
#empty_list = []
#for i in range (11):
#    result = i**2
#    empty_list.append(result)

#print(empty_list)   

#print([i**2 for i in range(11)])

#numbers = [4,3,1,4,1,5,9,4,24,4,2,4,2,4,6,5,4,4,4,25,25,4]
#empty_list = []
#for i in numbers:
#    if i%2==0:
#        empty_list.append(i)

#print(empty_list)   

#numbers = [4,3,1,4,1,5,9,4,24,4,2,4,2,4,6,5,4,4,4,25,25,4] # two line code
#print([i for i in numbers if i%2==0])




     
        
    


































