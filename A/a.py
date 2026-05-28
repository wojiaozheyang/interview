times=int(input('please enter the number of times you want to test:'))
for i in range(times):
    x,n=map(int,input('enter two numbers(split with space):').split())
    print(sum(x*[ 1 if y%2==1 else -1 for y in range(1,n+1)]))
