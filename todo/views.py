from django.shortcuts import render, redirect

def todo_index_view(request):
    if request.method == 'POST':
        todo = request.POST.get('todo')
        print(todo)
        return redirect('/')
    return render(request, 'todo/index.html')