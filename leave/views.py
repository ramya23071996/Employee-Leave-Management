from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .models import LeaveRequest
from .forms import LeaveRequestForm

# 🔁 Redirect root URL to login or home
def index(request):
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')

# 🏠 Home page after login
@login_required
def home(request):
    return render(request, 'leave/home.html')

# 📋 List of leave requests
class LeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leave/leave_list.html'
    context_object_name = 'leave_requests'

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return LeaveRequest.objects.all()
        return LeaveRequest.objects.filter(employee=user)

# 📝 Create a new leave request
class LeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'leave/leave_form.html'
    success_url = reverse_lazy('leave-list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        form.instance.status = 'Pending'
        return super().form_valid(form)

# ✏️ Update an existing leave request
class LeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'leave/leave_form.html'
    success_url = reverse_lazy('leave-list')

    def test_func(self):
        leave = self.get_object()
        user = self.request.user
        return user == leave.employee or user.is_staff or user.is_superuser

# 🗑️ Delete a leave request
class LeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = LeaveRequest
    template_name = 'leave/leave_confirm_delete.html'
    success_url = reverse_lazy('leave-list')

    def test_func(self):
        leave = self.get_object()
        user = self.request.user
        return user == leave.employee or user.is_superuser