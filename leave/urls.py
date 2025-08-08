from django.urls import path
from .views import index, home, LeaveListView, LeaveCreateView, LeaveUpdateView, LeaveDeleteView

urlpatterns = [
    path('', index, name='index'),  # Root URL redirects to login or home
    path('home/', home, name='home'),
    path('leave/', LeaveListView.as_view(), name='leave-list'),
    path('leave/create/', LeaveCreateView.as_view(), name='leave-create'),
    path('leave/<int:pk>/edit/', LeaveUpdateView.as_view(), name='leave-edit'),
    path('leave/<int:pk>/delete/', LeaveDeleteView.as_view(), name='leave-delete'),
]