from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def myreturn(req):
    new=[]
    name=["radha","rinky","Mita"]
    for data in name:
        new.append(data)
    
    return render(req,'index.html',{'new':new})
    