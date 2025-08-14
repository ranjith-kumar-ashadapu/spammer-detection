from django.contrib import admin
from .models import ClientRegister_Model, usertweets_Model, review_Model

@admin.register(ClientRegister_Model)
class ClientRegisterAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'city', 'actype', 'utype', 'created_at']
    list_filter = ['actype', 'utype', 'country', 'state', 'city']
    search_fields = ['username', 'email', 'city']
    readonly_fields = ['created_at']

@admin.register(usertweets_Model)
class UserTweetsAdmin(admin.ModelAdmin):
    list_display = ['uname', 'names', 'tcity', 'sanalysis', 'ratings', 'dislikes', 'created_at']
    list_filter = ['sanalysis', 'tcity', 'senderstatus']
    search_fields = ['uname', 'names', 'tdesc', 'topics']
    readonly_fields = ['created_at']

@admin.register(review_Model)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['uname', 'tname', 'sanalysis', 'dt']
    list_filter = ['sanalysis', 'dt']
    search_fields = ['uname', 'tname', 'ureview']
    readonly_fields = ['dt']
