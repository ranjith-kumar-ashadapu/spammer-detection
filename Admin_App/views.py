from django.contrib import messages 
from django.shortcuts import render, redirect
from Remote_User.models import ClientRegister_Model, usertweets_Model, review_Model
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_superuser:
            auth_login(request, user)
            return redirect('admin_home')
    return render(request, 'Admin/admin_login.html')

@login_required
def admin_home(request):
    total_users = ClientRegister_Model.objects.count()
    total_tweets = usertweets_Model.objects.count()
    spam_users = ClientRegister_Model.objects.filter(actype='Spam Account').count()
    fake_users = ClientRegister_Model.objects.filter(utype='Fake User').count()
    
    context = {
        'total_users': total_users,
        'total_tweets': total_tweets,
        'spam_users': spam_users,
        'fake_users': fake_users,
    }
    return render(request, 'Admin/AdminHome.html', context)

@login_required
def view_all_users(request):
    users = ClientRegister_Model.objects.all()
    return render(request, 'Admin/ViewAllUsers.html', {'users': users})

@login_required
def view_spam_users(request):
    spam_users = ClientRegister_Model.objects.filter(actype='Spam Account')
    return render(request, 'Admin/ViewSpamUsers.html', {'users': spam_users})

@login_required
def view_fake_users(request):
    fake_users = ClientRegister_Model.objects.filter(utype='Fake User')
    return render(request, 'Admin/ViewFakeUsers.html', {'users': fake_users})

@login_required
def view_all_tweets(request):
    tweets = usertweets_Model.objects.all()
    return render(request, 'Admin/ViewAllTweets.html', {'tweets': tweets})

@login_required
def view_all_reviews(request):
    reviews = review_Model.objects.all()
    return render(request, 'Admin/ViewAllReviews.html', {'reviews': reviews})
