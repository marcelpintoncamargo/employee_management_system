from django.urls import path
from . import views 

urlpatterns = [
    
    ## http://127.0.0.1:8000/employee/
    path('' , views.employee_list_function , name = 'employee_list_name'),
    ## http://127.0.0.1:8000/employee/3/edit/
    path('<int:id>/edit/' , views.employee_edit_function , name="employee_edit_name"),
    ## http://127.0.0.1:8000/employee/employee_form_add_path/"
    path('employee_form_add_path/', views.employee_add_function , name="employee_add_name"),
    ## http://127.0.0.1:8000/employee/employee_form_tweaks_add_path/"
    path('employee_form_tweaks_add_path/', views.employee_form_tweaks_add_function , name="employee_form_tweaks_add_name"),
    ## http://127.0.0.1:8000/employee/2/delete/  --> deleta automaticamente ...
    path('<int:id>/delete/', views.employee_delete_function , name="employee_delete_name"),

    ## ****************************** ADD A NEW USER ***************************************************
    ## http://127.0.0.1:8000/employee/add_model_user_path/
    path('employee_model_add_path/', views.employee_model_add_function , name="employee_model_add_name"),
    ## http://127.0.0.1:8000/employee/employee_model_add_submit_path/
    path('employee_model_add_submit_path/', views.employee_model_add_submit_function , name="employee_model_add_submit_name"),

    ## **************************** ADD A NEW PROFILE **************************************************
    ## http://127.0.0.1:8000/employee/profile_model_add_path/
    path('profile_model_add_path/', views.profile_model_add_function, name="profile_model_add_name"),
    ## http://127.0.0.1:8000/employee/profile_model_add_submit_path/
    path('profile_model_add_submit_path/', views.profile_model_add_submit_function, name="profile_model_add_submit_name"),

]