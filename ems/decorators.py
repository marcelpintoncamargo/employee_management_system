from django.http import HttpResponseRedirect , HttpResponse
from django.core.exceptions import PermissionDenied
from django.urls import reverse
from django.shortcuts import redirect

## This is a dynamic view
def role_required(allowed_roles = []):
    def decorator(view_func):
        def wrap(request, *args , **kwargs):
            if request.role in allowed_roles:
                return view_func(request , *args , **kwargs)
            else:
                raise PermissionDenied
                #return HttpResponseRedirect(reverse('employee_list'))
        return wrap
    return decorator
    

## This view is allowed just for Admin
def admin_only(view_func):
    def wrap(request, *args , **kwargs):
        if request.role == 'Admin':
            return view_func(request , *args , **kwargs)
        else:
            #raise PermissionDenied
            return HttpResponseRedirect(reverse('employee_list'))
    return wrap

## If the user is logged in then you go to a page. Otherwise you go to login page !
def unauthenticated_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        else:
            return view_func(request, *args, **kwargs)
    return wrapper_func


## In views.py I declare the following statement:
## @allowed_users(allowed_roles = ['admin'])
def allowed_users(allowed_roles=[]):
    def decorator(view_func):
        def wrapper_func(request, *args, **kwargs):

            group = None
            if request.user.groups.exists():
                group = request.user.groups.all()[0].name
            
            if group in allowed_roles:
                return view_func(request, *args, **kwargs)
            else:
                return HttpResponse("You are not authorezied to view this content")
        return wrapper_func
    return decorator            


def admin_only(view_func):
    def wrapper_function(request, *args, **kwargs):
        group = None
        if request.user.groups.exists():
            group = request.user.groups.all()[0].name

        if group == 'customer':
            return redirect('polls_list_name')
        
        if group == 'admin':
            return view_func(request, *args, **kwargs)

    return wrapper_function