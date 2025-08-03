from django.http.response import HttpResponse
from django.shortcuts import render , get_object_or_404, redirect
from django.http import HttpResponseRedirect 
from django.contrib.auth.models import User , Group
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.generic import DetailView
from django.views.generic.edit import UpdateView
from django.urls import reverse , reverse_lazy
from employee.forms import UserForm
from ems.decorators import role_required, admin_only
from django.contrib import messages
from .models import ProfileModel
from poll.models import Question_Model, Choice_Model, Answer_Model
from django.core.files.storage import FileSystemStorage
from datetime import datetime

def index_function(request):
    return HttpResponseRedirect("login_path")

def register_function(request):
    if request.method == "POST":
        if (request.POST.get('first_name') and request.POST.get('last_name') and
           request.POST.get('username') and request.POST.get('password1')):
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            username = request.POST.get('username')
            password1 = request.POST.get('password1')
            password2 = request.POST.get('password2')
            email = request.POST.get('email')

            if password1 == password2:
                if User.objects.filter(username = username).exists():
                    messages.info(request, 'Username already exists !!!')
                    return HttpResponseRedirect(reverse('register_name'))
                elif User.objects.filter(email = email).exists():
                    messages.info(request, 'Email already exists !!!')
                    return HttpResponseRedirect(reverse('register_name'))
                else:
                    user = User.objects.create_user(username = username, password = password1,
                                    email = email, first_name = first_name, last_name = last_name)

                    ## http://127.0.0.1:8000/admin/auth/group/  --> create a group called "customer"
                    ## group = Group.objects.get(name = "customer")
                    group, created = Group.objects.get_or_create(name = "customer")
                    user.groups.add(group)
                    user.save()
                    messages.info(request, 'User successfully created')
                    return HttpResponseRedirect(reverse('login_name'))
                    #return render(request , "auth/register.html")
            else:
                return render(request , "auth/register.html")
    else:
        return render(request , "auth/register.html")

def login_function(request):
    context = {}
    if request.user.is_authenticated: 
        return HttpResponseRedirect(reverse('success_name', args=[request.user.id]))
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username,password=password)
        if user:
            login(request,user)
            if request.GET.get('next',None):
                return HttpResponseRedirect(request.GET['next'])
            else:
                return HttpResponseRedirect(reverse('success_name',  args=[request.user.id]))
                # redirect to the function --> def success_function(request, id):
        else:
            messages.info(request, 'Invalid credentials !!!')
            return HttpResponseRedirect(reverse('login_name'))
            # redirect to the function --> def login_function(request):
    else:
        return render(request , "auth/login.html")

@login_required(login_url="/login_path/")
def success_function(request, id):
    context = {}
    #context['user'] = request.user         ## The ProfileModel gives me all information
    #context['users'] = User.objects.all()  ## about User (first_name, last_name, username,
    context['profile'] = ProfileModel.objects.get(user__id = id)  ## email, id)
    context['questions'] = Question_Model.objects.filter(created_by__id=id)
    context['answers'] = Answer_Model.objects.filter(answered_by__id = id)
    return render(request , "auth/success.html", context)

def user_logout(request):
    #if request.method == "POST":
    logout(request)
    return HttpResponseRedirect(reverse('login_name'))
    # redirect to the function --> def login_function(request):

@login_required(login_url="/login_path/")
def employee_list_function(request):
    # groups = request.user.groups.all()
    # if groups:
    #     role  = groups[0].name
    print (request.role)
    context = {}
    #context['users'] = User.objects.all()       ## The ProfileModel gives me all information
    context['title'] = 'Employees'               ## about User (first_name, last_name, username,
    context['profiles'] = ProfileModel.objects.all()  ## email, id)

    return render(request, 'employee/Profiles_data.html', context)

@login_required(login_url="/login_path/") 
#@role_required(allowed_roles=["Admin" , "HR"])
#@admin_only
def employee_add_function(request):
    #if request.role == "Admin":
        if request.method == 'POST':
            user_form = UserForm(request.POST)
            if user_form.is_valid():
                user_form.save()
                return HttpResponseRedirect(reverse('employee_list_name'))
                # redirect to the function --> def employee_list_function(request):
            else:
                return render(request , 'employee/add.html' , {"user_form" : user_form})
        else:
            user_form = UserForm() 
            return render(request , 'employee/add.html' , {"user_form" : user_form})
    #else:
    #    return HttpResponseRedirect(reverse('employee_list_name'))

@login_required(login_url="/login_path/")
def employee_model_add_function(request):
    return render(request, 'employee_models/add_user.html')

@login_required(login_url="/login_path/")
def employee_form_tweaks_add_function(request):
    user_form = UserForm() 
    return render(request , 'employee_models/add_form_tweaks_user.html' , {"user_form" : user_form})

@login_required(login_url="/login_path/")
def employee_model_add_submit_function(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email')

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username already exists !!!')
                return HttpResponseRedirect(reverse('employee_model_add_name'))
                # redirect to the function --> def employee_model_add_function(request):
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email already exists !!!')
                return HttpResponseRedirect(reverse('employee_model_add_name'))
                # redirect to the function --> def employee_model_add_function(request):
            else:
                user = User.objects.create_user(username=username, password=password1,
                                                email=email, first_name=first_name, last_name=last_name)

                ## http://127.0.0.1:8000/admin/auth/group/  --> create a group called "customer"
                ## group = Group.objects.get(name = "customer")
                group, created = Group.objects.get_or_create(name="customer")
                user.groups.add(group)
                user.save()
                messages.info(request, 'User successfully created')
                return HttpResponseRedirect(reverse('employee_model_add_name'))
                # redirect to the function --> def employee_model_add_function(request):
        else:
            return render(request, 'employee_models/add_user.html')
    else:
        return render(request, 'employee_models/add_user.html')

@login_required(login_url="/login_path/")
def profile_model_add_function(request):
    return render(request, 'employee_models/add_profile.html')

@login_required(login_url="/login_path/")
def profile_model_add_submit_function(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email')

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username already exists !!!')
                return HttpResponseRedirect(reverse('profile_model_add_name'))
                # redirect to the function --> def profile_model_add_function(request):
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email already exists !!!')
                return HttpResponseRedirect(reverse('profile_model_add_name'))
                # redirect to the function --> def profile_model_add_function(request):
            else:
                # user = User.objects.create_user(username=username, password=password1,
                #                                email=email, first_name=first_name, last_name=last_name)
                user = User()
                user.username = username
                user.set_password(password1)
                user.email = email
                user.first_name = first_name
                user.last_name = last_name
                user.save()
                ## http://127.0.0.1:8000/admin/auth/group/  --> create a group called "customer"
                ## group = Group.objects.get(name = "customer")
                group, created = Group.objects.get_or_create(name="customer")
                user.groups.add(group)
                user.save()

                profile = ProfileModel.objects.get(user__username = user.username)
                profile.designation = request.POST.get('designation')
                profile.salary = request.POST.get('salary')
                profile.gender = request.POST.get('gender')
                profile.phone = request.POST.get('phone')
                profile.updated_at = datetime.now()
                if request.FILES.get('profile_image') != None:
                    file = request.FILES['profile_image']
                    print('file image: ', file)
                    fs = FileSystemStorage()
                    profile_img = fs.save(file.name, file)  ## In this block I update profile picture !!!
                    profile.picture = profile_img

                profile.save()

                messages.info(request, 'User successfully created')
                return HttpResponseRedirect(reverse('profile_model_add_name'))
                # redirect to the function --> def profile_model_add_function(request):
        else:
            return render(request, 'employee_models/add_profile.html')
    else:
        return render(request, 'employee_models/add_profile.html')

@login_required(login_url="/login_path/")
def employee_edit_function(request , id):
    if request.method == 'POST':
        profile = ProfileModel.objects.get(user__id = id) # request.POST.get('profile_user_id')
        user = User.objects.get(id = id)                  # request.POST.get('profile_user_id')

        if request.FILES.get('profile_image') != None:
            file = request.FILES['profile_image']
            print('file image: ', file)
            fs = FileSystemStorage()
            profile_img = fs.save(file.name, file)       ## In this block I update profile picture !!!
            profile.picture = profile_img
        
        if user.email == request.POST.get('email'):  ## Usuario cadastrado possui mesmo email !
            pass
        elif (user.email != request.POST.get('email') and   ## Usuario cadastrado possui diferent email !
             User.objects.filter(email = request.POST.get('email')).count() == 0):
             pass                                               ## Mas o banco de dados não possui o email !
        else:
            messages.info(request, 'Email already taken')      ## Caso contrario (emails diferentes)
            profile = ProfileModel.objects.filter(id = id)     ## Banco de dados já possui o email !
            return render(request , 'employee/edit.html' , {'profiles' : profile})

        user.username = request.POST.get('username')
        user.first_name = request.POST.get('first_name')  ## Update --> User 
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()

        profile.designation = request.POST.get('designation') ## Update ---> ProfileModel
        profile.salary = request.POST.get('salary')
        profile.gender = request.POST.get('gender_options')
        profile.phone = request.POST.get('phone')
        profile.updated_at  = datetime.now()
        profile.save()

        #messages.success(request, "Profile Update Successfully")
        #return HttpResponseRedirect("update_student_path/" + str(student.id)+ "")
        return HttpResponseRedirect(reverse('employee_list_name'))
    else:
        #profile = ProfileModel.objects.filter(user__id = id) ## returns Queryset of models
        profile = ProfileModel.objects.get(user__id = id)     ## returns Model
        print('My Model :', profile)
        #print('Designation :', profile.designation)
        #return render(request , 'employee/edit.html', {'profiles' : profile} )
        return render(request, 'employee_models/edit_profile.html', {'profile': profile})

@login_required(login_url="/login_path/")
def employee_delete_function(request, id):
    user = get_object_or_404(User ,id=id)
    user.delete()
    return HttpResponseRedirect(reverse('employee_list_name'))

## Class based views
class ProfileUpdate(UpdateView):
    fields = ['designation', 'salary', 'picture']
    template_name = 'auth/profile_update.html'
    success_url = reverse_lazy('my_profile_name')

    def get_object(self):
        return self.request.user.profile

class MyProfile(DetailView):
    template_name = 'auth/profile.html'

    def get_object(self):
        return self.request.user.profile
    