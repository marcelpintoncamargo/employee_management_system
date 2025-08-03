from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static 
from django.conf import settings
from employee.views import (login_function, user_logout , success_function,
                            register_function, index_function, ProfileUpdate, MyProfile)

urlpatterns = [
    path('admin/', admin.site.urls),
    ## http://127.0.0.1:8000/polls
    path('polls/', include('poll.urls')),
    ## http://127.0.0.1:8000/employee/
    path('employee/', include('employee.urls')),


    path('' , index_function , name='index_name'),                       ## From employee app
    ## http://127.0.0.1:8000/login_path/
    path('login_path/' , login_function , name='login_name'),            ## From employee app
    ## http://127.0.0.1:8000/1/success/
    path('<int:id>/success/' , success_function , name='success_name'),  ## From employee app
    path('logout/' , user_logout , name='user_logout_name'),             ## From employee app
    ## http://127.0.0.1:8000/register_path/
    path('register_path/' , register_function , name='register_name'),   ## From employee app

    ## http://127.0.0.1:8000/profile/update
    path('profile/update', ProfileUpdate.as_view(), name = "update_profile_name"),
    ## http://127.0.0.1:8000/profile/
    path('profile/', MyProfile.as_view(), name="my_profile_name"),

] 

urlpatterns += static(settings.MEDIA_URL , document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root = settings.STATIC_ROOT)