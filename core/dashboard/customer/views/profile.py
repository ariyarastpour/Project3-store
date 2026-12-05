from django.views.generic import TemplateView, UpdateView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from accounts.models import Profile
from dashboard.permissions import IsCustomerUserType
from dashboard.customer.forms import ProfileForm, ChangePassForm


class CustomerDashboard(IsCustomerUserType, TemplateView):
    """صفحه اصلی داشبورد مشتری"""

    template_name = "dashboard/customer/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user_info"] = self.request.user
        context["profile"] = Profile.objects.get(user=self.request.user)
        return context


class ProfileView(IsCustomerUserType, SuccessMessageMixin, UpdateView):
    """ویرایش پروفایل مشتری"""

    template_name = "dashboard/customer/profile/profile.html"
    form_class = ProfileForm
    success_url = reverse_lazy("dashboard:customer:profile")
    success_message = "پروفایل شما با موفقیت تغییر کرد"

    def get_object(self, queryset=None):
        return Profile.objects.get(user=self.request.user)


class ChangePassView(IsCustomerUserType, SuccessMessageMixin, PasswordChangeView):
    """تغییر رمز عبور مشتری"""

    template_name = "dashboard/customer/profile/change-pass.html"
    form_class = ChangePassForm
    success_url = reverse_lazy("dashboard:customer:change-pass")
    success_message = "گذرواژه با موفقیت تغییر کرد"
