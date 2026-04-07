i = int(input("Enter a number: "))
teamp=i
cube_sum=0
while i>0:
    di=i%10
    cube_sum=cube=di**3
    i=i//10
if teamp==cube_sum:
    print("It is an Armstrong number")  
else:print("It is not an Armstrong number")