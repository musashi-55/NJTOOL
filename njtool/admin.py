from django.contrib import admin
from .models import CustomUser, Dictionary, Customer, Consultation

# 管理画面でこれらのデータを操作できるように登録
admin.site.register(CustomUser)
admin.site.register(Dictionary)
admin.site.register(Customer)
admin.site.register(Consultation)