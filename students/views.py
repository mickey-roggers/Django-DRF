from django.shortcuts import render
from  django.http import HttpResponse
# Create your views here.
def students(request):
    students=[
        {'id':1,'name':'Jane Doe','age':25}
    ]
    return HttpResponse(students)