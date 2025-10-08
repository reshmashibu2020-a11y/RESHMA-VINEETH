import myproject
import startproject

django-admin startproject myproject
cd myproject
python manage.py startapp webformapp

from django import forms

class ApplicationForm(forms.Form):
      name = forms.CharField(max_length=100, label='Full Name')
      email = forms.EmailField(label='Email Address')
      Phone = forms.CharField(max_length=100, label='Phone Number')
      gen = forms.CharField(max_length=100, label='Gender')
      dob = forms.DateTimeField(max_length=100, label='Date of Birth')
      bio = forms.CharField(widget=forms.Textarea, label='Short Bio')


from django.shortcuts import render
from . import forms
def contact_view(request,phone=None):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            Phone = form.cleaned_data['Phone']
            gen = form.cleaned_data['gen']
            dob = form.cleaned_data['dob']
            bio = form.cleaned_data['Short Bio']
            print(f"Received message from {name} ({email}): {phone} {gen} {dob} {bio}")
            return render(request, 'webformapp/thank_you.html', {'name': name})
        else:
            form = ApplicationForm()
            return render(request, 'webformapp/contact.html', {'form': form})



from django.urls import path
from .views import contact_view
urlpatterns = [path('contact/', contact_view, name='contact'),]
from django.urls import path, include
urlpatterns = [path('', include('webformapp.urls')),]


from django.db import models


class Feedback(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=100)
    gen = models.CharField(max_length=100)
    dob = models.DateTimeField()
    bio = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.email}) {self.phone} {self.gen} {self.dob} {self.bio}"




from django import forms
from .models import Feedback
class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['full_name', 'email', 'message','phone','gen','dob','bio']

from django.shortcuts import render, redirect
from .forms import FeedbackForm


def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')
    else:
        form = FeedbackForm()
    return render(request, 'webformapp/feedback.html', {'form': form})


def thank_you(request):
    return render(request, 'webformapp/thank_you.html')



from django.urls import path
from .views import feedback_view, thank_you

urlpatterns = [
    path('feedback/', feedback_view, name='feedback'),
    path('thank-you/', thank_you, name='thank_you'),
]





