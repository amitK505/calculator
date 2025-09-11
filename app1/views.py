
from django.shortcuts import render
def calculator(request):
    s=0
    try:

        if request.method=='POST':
            a=eval(request.POST.get('num1'))
            b=eval(request.POST.get('num2'))
            operator=request.POST.get("operator")
            if operator== "+":
                s=a+b
            elif operator=='-':
                s=a-b
            elif operator=='*':
                s=a*b
            elif operator=='/':
                s=a/b
            elif operator =='%':
                s=(a/b)*100

    except:


        print("invalid input")


    return render(request,'index.html',{'sn':s})
