# lambda aruguments : expression



#def add(a,b):
#    return a+b
#obj = add(10,5)
#print(obj)

# in lambda expression
#advance
#result = lambda a,b:a+b
#print(result(10,5))

# syntax 
# filter(function, iterable)

#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#def even(a):
#    return a%2==0
#result=filter(even,list_1)
#print(list(result))


#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#def even(a):
#    return a%2==0
#result=filter(even,list_1)
#print(list(result))

#advance
#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#result = filter(lambda a:a%2==0,list_1)
#print(list(result))

# syntax
# map(function, itearble,....)

#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#empty_list = []
#for i in list_1:
#    result = i**2
#    empty_list.append(i)

#print(empty_list)


#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#def even(a):
#    return a**2
#result = map(even,list_1)
#print(list(result))

#advance
#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#result = map(lambda a:a**2,list_1)
#print(list(result))


# syntax
# from functools import reduce
# reduce(function, iterable, [intializer])


# import functools
# functools.reduce()

# from functools import reduce
# reduce(function, iterable[, intilalizer])


#from functools import reduce
#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#def add(a,b):
#    return a+b
#result = reduce(add,list_1)
#print(result)



# advance
#from functools import reduce
#list_1=[3,4,5,67,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
#result = reduce(lambda a,b:a+b,list_1)
#print(result)


#def sample():
#    return 1+10
#obj = sample()
#print(obj)


#def sample():
#    yield 1
#    yield 2
#    yield 3
#obj = sample()
#print(obj.__next__()) 
#print(obj.__next__()) 
#print(obj.__next__())
    


    
    














