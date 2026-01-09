from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('about/',views.about,name="about"),
    path('contact/',views.contact,name="contact"),
    path('login/',views.login_view,name="login"),
    path('register/',views.registration,name="register"),
    path('add_notes/', views.add_notes, name='add_notes'),
    path('all_notes/', views.all_notes, name='all_notes'),
    path('edit/<int:id>/', views.edit_note, name='edit_note'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'),
    path('logout/', views.user_logout, name='logout'),
    path('subject/<int:subject_id>/', views.subject_notes, name='subject_notes'),
    path('topic/<int:topic_id>/', views.topic_notes, name='topic_notes'),

]