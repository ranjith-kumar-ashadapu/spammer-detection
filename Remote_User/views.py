from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.contrib import messages                     # NEW
from Remote_User.models import review_Model, ClientRegister_Model, usertweets_Model
import datetime


# -------------------------------------------------------
#  AUTHENTICATION
# -------------------------------------------------------
def register(request):
    """User self-registration."""
    if request.method == 'POST':
        username  = request.POST['username'].strip()
        email     = request.POST['email'].strip()
        password  = request.POST['password']
        phoneno   = request.POST['phoneno']
        country   = request.POST['country']
        state     = request.POST['state']
        city      = request.POST['city']

        if ClientRegister_Model.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')

        ClientRegister_Model.objects.create(
            username=username, email=email, password=password,
            phoneno=phoneno, country=country, state=state, city=city,
            actype='Normal', Reason='Nothing', utype='Normal', fureason='Nothing'
        )
        messages.success(request, 'Registration successful – please log-in.')
        return redirect('login')

    return render(request, 'RUser/Register.html')


def login(request):
    """Simple session-based login using ClientRegister_Model (no Django auth)."""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = ClientRegister_Model.objects.get(username=username, password=password)
            request.session['userid'] = user.id
            request.session['tcity']  = user.city
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('view_profile')
        except ClientRegister_Model.DoesNotExist:
            messages.error(request, 'Invalid username or password')

    return render(request, 'RUser/login.html')


def user_logout(request):
    request.session.flush()
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# -------------------------------------------------------
#  PROFILE
# -------------------------------------------------------
def view_profile(request):
    if 'userid' not in request.session:
        return redirect('login')
    obj = ClientRegister_Model.objects.get(id=request.session['userid'])
    return render(request, 'RUser/ViewYourProfile.html', {'object': obj})


# -------------------------------------------------------
#  TWEETS
# -------------------------------------------------------
POSITIVE  = {'good','nice','better','best','excellent','extraordinary','happy',
             'won','love','great'}
NEGATIVE  = {'worst','waste','poor','error','improve','bad'}
SEXUAL    = {'fuck','booms','suck','hottie','babe','beefy','hot'}
OFFENSIVE = {'shut','blast','kill','shoot','kick','murder'}
HATEFUL   = {'ridicules','nasty','horrible','bore','unhappy'}
VULGAR    = {'stupid','bastard','brutal','blady'}


def _classify(sentence: str) -> str:
    """Return sentiment class for a piece of text."""
    words = {w.lower() for w in sentence.split()}
    if words & POSITIVE:   return 'Positive'
    if words & NEGATIVE:   return 'Negative'
    if words & SEXUAL:     return 'Sexual'
    if words & OFFENSIVE:  return 'Offensive'
    if words & HATEFUL:    return 'Hateful'
    if words & VULGAR:     return 'Vulgar'
    return 'Neutral'


def post_tweet(request):
    if 'userid' not in request.session: return redirect('login')

    user   = ClientRegister_Model.objects.get(id=request.session['userid'])
    result = se = ''

    if request.method == 'POST':
        uname  = user.username
        tname  = request.POST['tname']
        uses   = request.POST['uses']
        cmd    = request.POST['tdesc']
        tcity1 = request.POST['city']

        # hashtag extraction
        if '#' in cmd:
            for part in cmd.split():
                if part.startswith('#'):
                    result = part.lstrip('#').rstrip('.,')
                    break

        se = _classify(cmd)

        # update user flags
        if se in ('Sexual', 'Offensive', 'Vulgar'):
            user.actype = 'Spam Account'
            user.Reason = f'Tweeted {se} content'
            user.save(update_fields=['actype', 'Reason'])

        usertweets_Model.objects.create(
            userId=user, uname=uname, tcity=tcity1, uses=uses,
            tdesc=cmd, topics=result, sanalysis=se,
            senderstatus='processed', names=tname
        )
        messages.success(request, 'Tweet posted successfully')
        return redirect('view_all_tweets')

    return render(request, 'RUser/Post_Tweet.html',
                  {'objc': user.username, 'tloc': user.city,
                   'result': result, 'se': se})


def view_all_tweets(request):
    return render(request, 'RUser/ViewAllTweets.html',
                  {'list_objects': usertweets_Model.objects.all()})


# -------------------------------------------------------
#  REVIEWS
# -------------------------------------------------------
def review(request, pk):
    if 'userid' not in request.session: return redirect('login')

    user        = ClientRegister_Model.objects.get(id=request.session['userid'])
    tweet       = get_object_or_404(usertweets_Model, id=pk)
    result = se = ''

    if request.method == 'POST':
        cmd      = request.POST['review']
        feedback = request.POST.get('feedback', '')
        se       = _classify(cmd)

        if '#' in cmd:
            for part in cmd.split():
                if part.startswith('#'):
                    result = part.lstrip('#').rstrip('.,')
                    break

        if se in ('Sexual', 'Offensive', 'Vulgar'):
            user.utype    = 'Fake User'
            user.fureason = f'Reviewed with {se} content'
            user.save(update_fields=['utype', 'fureason'])

        review_Model.objects.create(
            uname=user.username, tname=tweet.names,
            ureview=cmd, feedback=feedback,
            sanalysis=se
        )
        messages.success(request, 'Review submitted')
        return redirect('view_reviews')

    return render(request, 'RUser/Review.html',
                  {'objc': user.username, 'objc1': tweet.names,
                   'result': result, 'se': se})


def view_reviews(request):
    return render(request, 'RUser/Viewreviews.html',
                  {'list_objects': review_Model.objects.all()})


# -------------------------------------------------------
#  SIMPLE STATS
# -------------------------------------------------------
def rate(request, pk):
    tweet = get_object_or_404(usertweets_Model, id=pk)
    tweet.ratings += 1
    tweet.save(update_fields=['ratings'])
    return redirect('view_all_tweets')


def dislike(request, pk):
    tweet = get_object_or_404(usertweets_Model, id=pk)
    tweet.dislikes += 1
    tweet.save(update_fields=['dislikes'])
    return redirect('view_all_tweets')


def view_trending(request):
    topic = (usertweets_Model.objects
             .values('topics')
             .annotate(count=Count('topics'))
             .order_by('-count')[:20])
    return render(request, 'RUser/ViewTrending.html', {'objects': topic})
