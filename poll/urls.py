from django.urls import path
from . import views

urlpatterns = [
    ## http://127.0.0.1:8000/polls/add/
    path('add/' , views.PollView.as_view() , name = 'poll_add'),
    ## http://127.0.0.1:8000/polls/2/edit
    path('<int:id>/edit/' , views.PollView.as_view() , name = 'poll_edit_name'),
    ## http://127.0.0.1:8000/polls/2/delete
    path('<int:id>/delete/' , views.PollView.as_view() , name = 'poll_delete' ),

    # CRUD (Create, Read, Update, Delete) through Models Operation...
    ## http://127.0.0.1:8000/polls/polls_add_path/
    path('polls_add_path/' , views.polls_add_function , name = 'polls_add_name'),
    ## http://127.0.0.1:8000/polls/polls_add_submit_path/
    path('polls_add_submit_path/' , views.polls_add_submit_function , name = 'polls_add_submit_name'),
    ## http://127.0.0.1:8000/polls/2/edit_path_model
    path('<int:id>/edit_path_model/' , views.polls_edit_function , name = 'polls_edit_name'),
    ## http://127.0.0.1:8000/polls/2/delete_path_model
    path('<int:id>/delete_path_model/' , views.polls_delete_function , name = 'polls_delete_name' ),


    ## http://127.0.0.1:8000/polls/list
    path('list/', views.index, name='polls_list_name'),
    ## http://127.0.0.1:8000/polls/2/details
    path('<int:id>/details/' , views.details_function, name="poll_details_name"),
    ## http://127.0.0.1:8000/polls/1/
    path('<int:id>/', views.vote_poll_function , name="vote_poll_name")
]
