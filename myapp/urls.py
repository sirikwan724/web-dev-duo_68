from django.urls import path

from myapp.views import *
from myapp.htmx_views import *
from . import views

# route
urlpatterns = [
    path('', home),
    path('register', register, name='register'),
    path('login', login, name='login'),
    path('logout', logout, name='logout'),
    path('students', students),
    # path('students2', students2), # FBV
    path('students2', Student2View.as_view()), # CBV

    path('student/', StudentListView.as_view(), name='student_list'),
    path('student/create/', StudentCreateView.as_view(), name='student_create'),
    path('student/<int:pk>/', StudentReadView.as_view(), name='student_read'),
    path('student/update/<int:pk>/', StudentUpdateView.as_view(), name='student_update'),
    path('student/delete/<int:pk>/', StudentDeleteView.as_view(), name='student_delete'),
    
    #part2
    path('layout-learning/', LayoutLearningView.as_view(), name='layout-learning'),
    path('component-learning/', ComponentLearningView.as_view(), name='component-learning'),
    path('alpinejs-learning/', AlpineJSLearningView.as_view(), name='alpinejs-learning'),

    #activity uri
    path('activities/', ActivityListView.as_view(), name='activity_list'),
    path('activities/create/', ActivityCreateView.as_view(), name='activity_create'),
    path('activities/<int:pk>/delete', ActivityDeleteView.as_view(), name= 'activity_delete'),

    #detail view activity
    path('activities/<int:pk>', ActivityBuilderView.as_view(), name='activity_builder'),

    path('activities/<int:activity_id>/questions/create/', QuestionCreateView.as_view(), name='question_create'),
    path('questions/<int:pk>/delete/', QuestionDeleteView.as_view(), name= 'question_delete'),

    path('questions/<int:pk>/', question_detail, name='question_detail'),

    path('questions/<int:question_id>/choices/create/', choice_create, name='choice_create'),
    path('questions/<int:choice_id>/choices/delete/', choice_delete, name = 'choice_delete'),
    path('questions/<int:choice_id>/choices/toggle-correct/',choice_toggle_correct, name='choice_toggle_correct'),

    path('htmx_items/', items_list, name='htmx_items_list'),
    path('htmx_items/create/', item_create, name='htmx_item_create'),
    path('htmx_items/<int:pk>/update', item_update, name='htmx_item_update'),
    path('htmx_items/<int:pk>/detail', item_detail ,name='htmx_item_detail'),

    path('info', info),
    path('data', data),
    path('pdf', pdf),
    path('contact_form', contact_form2),

    path("robot/", views.robot_list, name="robot_list"),
    path("robot/<int:pk>/delete/", views.robot_delete, name="htmx_item_delete"),
]
# winget install httpie