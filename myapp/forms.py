from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from myapp.models import Member, Student, Activity, Question

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'  # ('name', 'dob', 'email')


class MemberCreateForm(UserCreationForm): # Register
    class Meta:
        model = Member
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'phone', 'dob']
        widgets = {
            'password': forms.PasswordInput(),
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }

class MemberUpdateForm(UserChangeForm): # Update
    class Meta:
        model = Member
        fields = ['password', 'first_name', 'last_name', 'phone', 'dob']
        widgets = {
            'password': forms.PasswordInput(),
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }
    
class MemberLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ["title", "description", "is_active"]
        widgets = {
            "title" : forms.TextInput(attrs={
                "class" : "rounded border-gray-600 p-4 bg-gray-50",
                "placeholder" : "ใส่ชื่อกิจกรรมของคุณ...",
            }),
            "description" : forms.Textarea(attrs={
                "class" : "rounded border-gray-600 p-4 bg-gray-50",
                "placeholder" : "ใส่คำอธิบายกิจกรรมของคุณ...",
            }),
            "is_active" : forms.CheckboxInput(attrs={
                "class" : "rounded border-gray-600 accent-pink-500",
            })
        }

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["text", "order"]
        widgets = {
            "text" : forms.TextInput(attrs={
                "class" : "w-full rounded border-gray-600 p-4 bg-gray-50",
                "placeholder" : "ใส่คำถามของคุณ...",
            }),
        }