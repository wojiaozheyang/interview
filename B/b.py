import time
times=int(input('please enter the number of times you want to test:'))
for i in range(times):
    n=int(input('enter a number:'))
    min=0
    max=0
    s_time=time.time()
    for x in range(n//6,n//4+1):
        if n%4==0:
            max=n//4
        if n%6==0:
            min=n//6
            if max==0 or min>max:
                max=min    
        if n%4==0 and n%6==0:
            min=n//6
            max=n//4
            break
        if (n-4*x)%6==0:
            result=x+int((n-4*x)/6)
            print(f'{n}={x}*4+{result-x}*6')
            if min==0 or result<min:
                min=result
            if max==0 or result>max:
                max=result
    if min==0 or max==0:
        print(-1)        
    e_time=time.time()
    print(f'time taken:{e_time-s_time}')
    print(f'{min} {max}')