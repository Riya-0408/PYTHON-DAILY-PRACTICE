num=153
temp=num
add=0
count=0
dig=0
while temp>0:
	dig=temp%10
	add=add+1
	temp=temp//10
temp=num
while temp>0:
	dig=temp%10
	count=count+dig**add
	temp=temp//10
if count==num:
        print("armstrong")
else:
        print("not armstrong")
