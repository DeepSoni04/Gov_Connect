"""gov URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from govapp import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('about',views.about),
    path('login',views.login),
    path('register',views.registerpage),
    path('fetchdata',views.fetchlog),
    path('insertdata',views.register),
    path('blogdetail/<int:id>',views.blog_detail),
    path('addcomment', views.add_comment),
    path('contact',views.contactpage),
    path('contactdata',views.addcontact),
    path('add_application/<int:id>',views.add_application),
    path('viewpolicy/<int:id>',views.view_policy),
    path('singlepolicy/<int:single_id>',views.singlepolicy, name='singlepolicy'),
    path('applypolicy/<int:pid>',views.apl_policy, name='applypolicy'),
    path('logout',views.logout, name='logout'),
    path('myapplications',views.my_applied_policies, name='myapplications'),
    path('policydetail/<int:id>', views.policy_details, name='policy_details'),
] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
