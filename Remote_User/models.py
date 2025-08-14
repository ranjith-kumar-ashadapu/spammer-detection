from django.db import models
import datetime

class ClientRegister_Model(models.Model):
    username  = models.CharField(max_length=100, unique=True)
    email     = models.EmailField(max_length=100)
    password  = models.CharField(max_length=100)
    phoneno   = models.CharField(max_length=15)
    country   = models.CharField(max_length=100)
    state     = models.CharField(max_length=100)
    city      = models.CharField(max_length=100)
    actype    = models.CharField(max_length=50, default='Normal')    # Normal | Spam Account
    Reason    = models.TextField(default='Nothing')
    utype     = models.CharField(max_length=50, default='Normal')    # Normal | Fake User
    fureason  = models.TextField(default='Nothing')
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.username

    class Meta:
        db_table = 'client_register'

class usertweets_Model(models.Model):
    userId       = models.ForeignKey(ClientRegister_Model, on_delete=models.CASCADE)
    uname        = models.CharField(max_length=100)
    names        = models.CharField(max_length=200)
    tcity        = models.CharField(max_length=100)
    uses         = models.CharField(max_length=200)
    tdesc        = models.TextField()
    topics       = models.CharField(max_length=200, blank=True, null=True)
    sanalysis    = models.CharField(max_length=50, default='Neutral')
    senderstatus = models.CharField(max_length=50, default='process')
    ratings      = models.IntegerField(default=0)
    dislikes     = models.IntegerField(default=0)
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f'{self.uname}-{self.names}'

    class Meta:
        db_table  = 'user_tweets'
        ordering  = ['-created_at']

class review_Model(models.Model):
    uname     = models.CharField(max_length=100)
    tname     = models.CharField(max_length=200)
    ureview   = models.TextField()
    feedback  = models.TextField(blank=True, null=True)
    sanalysis = models.CharField(max_length=50, default='Neutral')
    dt        = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self): return f'Review by {self.uname} on {self.tname}'

    class Meta:
        db_table  = 'reviews'
        ordering  = ['-dt']
