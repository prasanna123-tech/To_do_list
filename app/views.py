from django.shortcuts import render,redirect
from .models import To_Do , History

# Create your views here.
def register(request):
    if request.method == 'POST':
        task=request.POST.get('TASK')
        desc=request.POST.get('desc')
        #print(task,desc)
        To_Do.objects.create(task=task,desc=desc)
        #print('added')
        return redirect('list')
    
    return render(request,'register.html')

def list_display(request):
    data=To_Do.objects.all()
    context={'data':data}
    return render(request,'list.html',context)

def single(request,id):
    data=To_Do.objects.get(id=id)
    context={
        'data':data
    }
    return render(request,'single.html',context)

def update(request,pk):
    data=To_Do.objects.get(id=pk)
    if request.method == 'POST':
        task=request.POST.get('TASK')
        desc =request.POST.get('desc')
        #print(task,desc)
        data.task=task
        data.desc=desc
        data.save()
        return redirect('list')
    context ={
        'data':data,
        'var':True
    }
    return render(request,'edit.html',context)

def delete(request,id):
    data=To_Do.objects.get(id=id)
    History.objects.create(task=data.task,desc=data.desc)
    data.delete()
    return redirect('list')

def his(request):
    data=History.objects.all()
    if request.method == 'POST':
        data.delete()
    context={'data':data}
    return render(request,'history.html',context)


