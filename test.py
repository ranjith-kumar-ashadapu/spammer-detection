import os
import sys
from django.conf import settings

# ---------------- Django minimal settings ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
settings.configure(
    DEBUG=True,
    SECRET_KEY='mysecretkey',
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=['*'],
    MIDDLEWARE=[
        'django.middleware.common.CommonMiddleware',
        'django.middleware.csrf.CsrfViewMiddleware',
        'django.middleware.clickjacking.XFrameOptionsMiddleware',
        'django.contrib.sessions.middleware.SessionMiddleware',
    ],
    INSTALLED_APPS=[
        'django.contrib.contenttypes',
        'django.contrib.sessions',
        'django.contrib.staticfiles',
        'django.contrib.auth',
        'main',
    ],
    DATABASES={
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
        }
    },
    TEMPLATES=[{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
    }],
)

# ---------------- Django setup ----------------
import django
django.setup()
from django.db import models
from django.shortcuts import render, redirect
from django.urls import path
from django.db.models import Count
from django.http import HttpResponse
from django.utils import timezone

# ---------------- Models ----------------
class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    phoneno = models.CharField(max_length=20)
    country = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)

class usertweets_Model(models.Model):
    userId = models.ForeignKey(ClientRegister_Model, on_delete=models.CASCADE)
    uname = models.CharField(max_length=100)
    tcity = models.CharField(max_length=50)
    uses = models.CharField(max_length=50)
    tdesc = models.TextField()
    topics = models.CharField(max_length=100)
    sanalysis = models.CharField(max_length=20)
    names = models.CharField(max_length=50)
    ratings = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)

class review_Model(models.Model):
    uname = models.CharField(max_length=100)
    ureview = models.TextField()
    sanalysis = models.CharField(max_length=20)
    dt = models.DateTimeField()
    tname = models.CharField(max_length=100)
    feedback = models.TextField()

# ---------------- Views ----------------
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def Register(request):
    if request.method == "POST":
        ClientRegister_Model.objects.create(
            username=request.POST.get('username'),
            email=request.POST.get('email'),
            password=request.POST.get('password'),
            phoneno=request.POST.get('phoneno'),
            country=request.POST.get('country'),
            state=request.POST.get('state'),
            city=request.POST.get('city'),
        )
        return HttpResponse("<h1>Registered Successfully</h1>")
    return HttpResponse('''<form method="post">
        Username: <input name="username"><br>
        Email: <input name="email"><br>
        Password: <input name="password"><br>
        Phone: <input name="phoneno"><br>
        Country: <input name="country"><br>
        State: <input name="state"><br>
        City: <input name="city"><br>
        <button type="submit">Register</button>
    </form>''')

@csrf_exempt
def Post_Tweet(request):
    if request.method == "POST":
        tweet_text = request.POST.get('tdesc')
        spam_words = ['spam', 'fake', 'scam']
        status = 'Negative' if any(w in tweet_text.lower() for w in spam_words) else 'Positive'
        user = ClientRegister_Model.objects.first()  # First user for demo
        usertweets_Model.objects.create(
            userId=user,
            uname=user.username,
            tcity=request.POST.get('tcity'),
            uses=request.POST.get('uses'),
            tdesc=tweet_text,
            topics=request.POST.get('topics'),
            sanalysis=status,
            names=request.POST.get('names')
        )
        return HttpResponse("<h1>Tweet Posted</h1>")
    return HttpResponse('''<form method="post">
        City: <input name="tcity"><br>
        Uses: <input name="uses"><br>
        Description: <textarea name="tdesc"></textarea><br>
        Topics: <input name="topics"><br>
        Names: <input name="names"><br>
        <button type="submit">Post Tweet</button>
    </form>''')

def ViewAllTweets(request):
    tweets = usertweets_Model.objects.all()
    output = "<h1>All Tweets</h1>"
    for t in tweets:
        output += f"<p>{t.uname} ({t.sanalysis}): {t.tdesc}</p>"
    return HttpResponse(output)

def ViewTrending(request):
    trending = usertweets_Model.objects.values('topics').annotate(count=Count('topics')).order_by('-count')[:5]
    output = "<h1>Trending Topics</h1>"
    for t in trending:
        output += f"<p>{t['topics']} - {t['count']} tweets</p>"
    return HttpResponse(output)

# ---------------- URLs ----------------
urlpatterns = [
    path('register/', Register),
    path('post_tweet/', Post_Tweet),
    path('tweets/', ViewAllTweets),
    path('trending/', ViewTrending),
]

# ---------------- Runserver ----------------
if __name__ == "__main__":
    from django.core.management import execute_from_command_line
    if not os.path.exists(os.path.join(BASE_DIR, 'db.sqlite3')):
        execute_from_command_line([sys.argv[0], 'makemigrations', __name__])
        execute_from_command_line([sys.argv[0], 'migrate'])
    execute_from_command_line([sys.argv[0], 'runserver'])