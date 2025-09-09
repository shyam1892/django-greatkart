from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account
# Register your models here.
class AccountAdmin(UserAdmin):
  list_display = ('email', 'username', 'first_name', 'last_name', 'created_at', 'last_login', 'is_admin', 'is_staff')
  search_fields = ('email', 'username')
  readonly_fields = ('created_at', 'last_login')
  list_display_links = ('email', 'username')
  ordering = ['-created_at']

  filter_horizontal = ()
  list_filter = ()
  fieldsets = ()

admin.site.register(Account, AccountAdmin)
