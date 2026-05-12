from django.shortcuts import render, redirect
from .forms import EventRegistrationForm

# Create your views here.
def event_create(request):
    if request.method == "POST":
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_create')
    else:
        form = EventRegistrationForm()
    
    return render(request, 'event_form.html', {'form':form})