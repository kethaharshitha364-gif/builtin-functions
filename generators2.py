#yield vs return
'''def mygen():
    return "python"
    return "java"
    return "ml"
print(mygen())'''
#here we will get output is python because return can print only once.
'''def mygen():
    #return "python"
    #return "java"
    #return "ml"
    return "python","java","ml"
print(*mygen())'''

'''def mygen():
    yield "vij"
    yield "hyd"
    yield "vzg"
print(mygen())'''


'''def mygen():
    yield "vij"
    yield "hyd"
    yield "vzg"
print(*mygen())'''

#next() by using next() we can get output in line by line.
'''def mygen():
    yield "vij"
    yield "hyd"
    yield "vzg"
#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))'''


#built-in-functions
#fromkeys()
'''a="codegnan"
print(a)

print(list(a))

print(tuple(a))

print(set(a))

#print(dict(a))

b=dict.fromkeys(a)
print(b)

b=dict.fromkeys(a,"harshi")
print(b)

#to change values we will use like this.only once it can be change.
b["c"]="python"
print(b)'''

#eval()
'''while True:
    a=int(input("a value:"))
    b=int(input("b value:"))
    print(a+b)'''

'''while True:
    a=int(float("a value:"))
    b=int(float("b value:"))
    print(a+b)'''

'''while True:
    a=input("a value:")
    b=input("b value:")
    print(a+b)'''

'''while True:
    a=eval(input("a value:"))
    b=eval(input("b value:"))
    print(a+b)'''

#zip() we can combine multiple collections into  a single collection.

'''a=[10,20,30,40,50]
names=["harshi","mrudhu","ammu","prasana","gayatri"]
print(a+names)

b=zip(a,names)
print(b)

c=list(zip(a,names))
print(c)

d=tuple(zip(a,names))
print(d)'''

'''a=[10,20,30,40,50,60]
names=["harshi","mrudhu","ammu","prasana","gayatri"]
print(a+names)
b=tuple(zip(a,names))
print(b)'''

#enumerate() we can give the count to the collection
'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(names):
    print(i)'''


'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(len(names)):
    print(i,names[i])'''

'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(len(names)):
    print(i,names[i])
b=dict(enumerate(names))
print(b)'''

'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(len(names)):
    print(i,names[i])
b=list(enumerate(names))
print(b)'''

'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(len(names)):
    print(i,names[i])
b=tuple(enumerate(names,100))
print(b)'''

'''names=["harshi","mrudhu","ammu","prasana","gayatri"]
for i in range(len(names)):
    print(i,names[i])
b=set(enumerate(names))
print(b)'''

#task1
#write a function to calculate 2*x+5
'''x=5
def calculate():
    print(2*x+5)
calculate()'''
    
'''def f():
    x=int(input("value"))
    print(2*x+5)
f()''' #runtime

#anonymous functions are name less functions a keyword called as lambda.to create anonymous functions.
#syntax
#a=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input("value"))
b=lambda x:2*x+5
print(b(a))''' #runtime

'''a="python"
b=lambda a:a.upper()
print(b(a))'''

'''a="python course"
b=lambda a:a.title()
print(b(a))'''

#task2
'''a=input("fname")
b=input("lname")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

#task3
'''a,b=[str(x) for x in input("names").split(",")]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

'''a,b=input("names").split(",")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''
