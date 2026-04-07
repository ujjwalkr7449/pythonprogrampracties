i = int(input("Enter a number: "))
original_i = i
temp = i
cube_sum = 0
while temp > 0:
    digit = temp % 10
    cube_sum += digit ** 3
    temp //= 10

if original_i == cube_sum:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")
