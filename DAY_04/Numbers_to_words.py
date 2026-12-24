one =["Zero","One","Two","Three","Four","Five","Six","Seven","Eight","Nine","Ten","Eleven","Twelve","Thirteen","Fourteen","Fifteen","Sixteen","Seventeen","Eighteen","Nineteen"] #0-19

tens=[" ","","Twenty","Thirty","Fourty","Fifty","Sixty","Seventy","Eighty","Ninety"]# multiple of ten
num=int(input("Enter a number(0-999):"))
if num<20:
    result=one[num] #direct 0-9
elif num<100:
    result=tens[num//10] #tens digit 
    if num%10:
        result+=" "+one[num%10]#ones  digit 
else:
    result=one[num//100]+ "Hundred" # hundreds
    if num%100:
        remaining=num%100 # last two digits
        if remaining < 20:
            result+=" " + one[remaining]  # corresponding values 
        else:
            result+=" "+tens[remaining//10]  #tens 
            if remaining %10: #ones 
                result+=" " + one[remaining % 10]
print(result)
