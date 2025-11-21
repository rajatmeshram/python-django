from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from service.models import Service
from contact.models import Contact
def home(request):
    serviceData = Service.objects.all().order_by('service_title')[:2]
    data={
        'title':'Rajat',
        'clist':['rajat','jphn','shaun'],
        'serviceData':serviceData
    }
    return render(request,'index.html',data)


def aboutus(request):
    if request.method == "GET":
        output=request.GET.get('output')
    return render(request,'about.html',{'output':output})

def userform(request):
    sum=0
    data={}
    try:
        n1= int(request.POST.get('num1'))
        n2= int(request.POST.get('num2'))
        sum = n1+n2
        data={
            'n1':n1,
            'n2':n2,
            'output':sum
        }
        url='/about/?output={}'.format(sum)
        return HttpResponseRedirect(url)
    except:
        pass
    return render(request,'form.html',data)  

def calculator(request):
     output=''
     try:
        if request.method == "POST":
            n1= int(request.POST.get('num1'))
            n2= int(request.POST.get('num2'))
            opr = request.POST.get('oper')
            if opr == '+':
                output = n1+n2;
            elif opr == '-':
                output = n1-n2;
            elif opr == '/':
                output = n1/n2;
            elif opr == '*':
                output = n1*n2;
     except:
        output='inavalid'

     return render(request,'calculator.html', {'output':output})  

def serviceDta(request,serviceid):
    serviceData = Service.objects.get(id=serviceid)
    data = {
        'services':serviceData
    }
    return render(request,'service.html', data) 

def saveContact(request):

    if request.method == "POST":
       name=request.POST.get('name')
       email=request.POST.get('email')
       phone=request.POST.get('phone')
       comment=request.POST.get('comment')
       data = Contact(name=name,email=email,phone=phone,comment=comment)
       data.save()
    return render(request,'contact.html')