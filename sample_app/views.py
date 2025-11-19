from django.http import HttpResponse
from django.shortcuts import render
import pymysql

def homepage(request):
    return render(request, 'home.html')

def contactpage(request):
    dbConObj =  pymysql.connect(
			 host='localhost', 
        		 user='root',  
		         password = 'root', 
			 db='pythonsessiondbs')
    cursorObj = dbConObj.cursor()
    cursorObj.execute("select * from cricket")
    cricInfo = cursorObj.fetchall()
    #print(cricInfo)
    return render(request, 'contact.html',{'cinfo':cricInfo})

def loginpage(request):
    return render(request, 'login.html')

def register(request):
    if request.method == "GET":
        return render(request, 'stdreg.html')
    if request.method == "POST":
        crno = request.POST['txtCrNo']
        cname = request.POST['txtCrName']
        cruns = request.POST['txtRuns']
        cgame = request.POST['ddlCric']
        dbConObj =  pymysql.connect(
			 host='localhost', 
        		 user='root',  
		         password = 'root', 
			 db='pythonsessiondbs')
        cursorObj = dbConObj.cursor()
        inscmd = "Insert into Cricket values(%s, %s, %s, %s)"

        cursorObj.execute(inscmd, (crno, cname, cruns, cgame))
        dbConObj.commit()
        dbConObj.close()
        info = cname + ' Cricketer Registerd'
        return render(request, 'stdreg.html',{'msg':info})
