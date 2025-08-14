from django.http import HttpResponse
from django.shortcuts import render
from .models import Feedback
from .forms import FeedbackForm, UserRegistrationForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
# Create your views here.


def index(request):
    return render(request, 'index.html')


def list_feedback(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback_list.html', {'feedbacks': feedbacks})

@login_required
def create_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST, request.FILES)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()

            return redirect('list_feedback')

    else:
        form = FeedbackForm()

    return render(request, 'feedback_form.html', {'form': form})


@login_required
def edit_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, pk=feedback_id, user = request.user)
    if request.method == 'POST':
        form = FeedbackForm(request.POST, request.FILES, instance=feedback)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            return redirect('list_feedback')
    else:
        form = FeedbackForm()
    return render(request, 'feedback_form.html', {'form': form})


@login_required
def delete_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, pk=feedback_id, user = request.user)
    
    if request.method == 'POST':
        feedback.delete()
        return redirect('list_feedback')
    return render(request, 'feedback_confirm_delete.html', {'feedback': feedback})


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('list_feedback')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})