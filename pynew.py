start=int(input(" Enter your starting number:"))
end=int(input(" Enter your ending number:"))
for num in range(start,end+1):
    if num<2:
        continue
    isprime=True
    for i in range(2,num):
        if num%i==0:
            isprime=False
            break
    if isprime==True:
        print(num)
