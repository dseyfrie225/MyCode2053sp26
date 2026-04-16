
print("Hello World")


# Comment



x = 10
y = 1
z = 2
x="hello"

x=100/10
print(x)
x=int(y)
print(x)

min_value=min(1,3)
min_value=min([4,3,5,6])
r=2**4
r=pow(2,4)
print(r)

if x>10:
    x=5
    y=100

if x>10 and y<5:
    x=0
    y=100

if x>10 or y<20:
    x=0
    y=100

if x>10:
    print("x")
elif y>10:
    print("y")
else:
    print("neither")


for i in range(5):
    print(i)

lst=[1,2,3,4,5]
for i in range(len(lst)-1,-1,-1):
    print(i, lst[i])

for i, num in enumerate(lst):
    print(i, num)

for value in lst:
    print(value)



for i in range(20):
    if(i%3==0):
        print(i)

count=1
sum=0
while count<=50:
    if(count%2==0):
        sum+=count
    count+=1
print(sum)

numbers=[5,8,2,15,10,3,7]
for num in numbers:
    if(num>5):
        print(num, end=" ")

def hello():
    print("Hello World!")
hello()

def greeting(name="buddy"):
    print("Hello",name)
greeting("Bob")
greeting()

demo="Bobs email address is"
email="bob@gmail.com"
my_string= demo+" "+email
print(my_string)

last_char=email[-1]
print(last_char)

if "gmail" in email:
    print("has a gmail address")

#string-slicing
domain=email[4:]
print(domain)