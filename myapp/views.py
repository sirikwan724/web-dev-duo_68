import io
import sys
from datetime import date
from django.http import FileResponse, HttpResponse, JsonResponse
from django.shortcuts import redirect, render, reverse, get_object_or_404 
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
# from django.views.generic.base import TemplateView

from django.contrib.auth import authenticate, login as auth_login 
from django.contrib.auth import logout as auth_logout
from reportlab.pdfgen import canvas
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

from myapp.forms import MemberCreateForm, MemberLoginForm, StudentForm, ActivityForm, QuestionForm
from myapp.htmx_views import ITEMS
from myapp.models import Student, Activity, Question, Choice

from django.views.decorators.csrf import get_token
from django.views.decorators.http import require_http_methods




# Create your views here.
def home(request):
    response = HttpResponse('Welcome to Thailand')
    return response

@login_required(login_url='login')
def students(request):
    context = {}
    context['students'] = Student.objects.all()
    context['students'] = Student.objects.filter(name='Anna Aaaaa')  # Example filter
    context['students'] = Student.objects.filter(name__contains='Aaaaa')  # Example filter
    context['students'] = Student.objects.filter(name__icontains='Aaaaa')  # Example filter
    context['students'] = Student.objects.filter(name__startswith='Aaaaa')  # Example filter
    context['students'] = Student.objects.filter(name__endswith='Aaaaa')  # Example filter
    context['students'] = Student.objects.filter(name__in=['Anna Aaaaa', 'Benedict Bbbbbbb'])  # Example filter
    context['students'] = Student.objects.filter(name__regex=r'^A.*')  # Example filter using regex     
    context['students'] = Student.objects.filter(name__iregex=r'^A.*')  # Example filter using case-insensitive regex
    context['students'] = Student.objects.filter(name__icontains='Aaaaa', dob__year__gte=2000)  # Example filter with multiple conditions
    context['students'] = Student.objects.filter(name__icontains='Aaaaa').order_by('dob')  # Example filter with ordering
    context['students'] = Student.objects.filter(dob__range=(date(2000,1,1), date(2002,2,3))).order_by('-dob')  # Example filter with descending order
    context['students'] = Student.objects.filter(dob__year=2000).order_by('dob')  # Example filter by year
    context['students'] = Student.objects.filter(dob__month=1).order_by('dob')  # Example filter by month
    context['students'] = Student.objects.filter(dob__day=1).order_by('dob')  # Example filter by day
    context['students'] = Student.objects.filter(dob=date(2000,1,1))  # Example filter by year, month, and day
    context['students'] = Student.objects.exclude(dob__year=2000)   # Example exclude filter out by year
    context['students'] = Student.objects.exclude(name__icontains='ก').order_by('-dob')  # Example exclude filter out by name containing 'ก' and order by dob descending
    return render(request, 'myapp/students.html', context)

def students2(request):
    context = {}
    context['students'] = Student.objects.all()
    return render(request, 'myapp/students2.html', context)

class Student2View(View):
    def get(self, request):
        context = {
            'students': Student.objects.all()
        }
        return render(request, 'myapp/students2.html', context)

def info(request):
    r = HttpResponse(sys.version)
    return r

def data(request):
    d = {
        '67000000': { 
            'first_name': 'Anna',
            'last_name': 'Aaaaa'
        },
        '67000001': {
            'first_name': 'Benedict',
            'last_name': 'Bbbbbbb'
        }
    }
    return JsonResponse(d)

@login_required(login_url='login')
def pdf(request):
    # Create a file-like buffer to receive PDF data.
    buffer = io.BytesIO()

    # Create the PDF object, using the buffer as its "file."
    p = canvas.Canvas(buffer)

    # Draw things on the PDF. Here's where the PDF generation happens.
    # See the ReportLab documentation for the full list of functionality.
    p.drawString(100, 100, "I am a PDF.")
    
    # Close the PDF object cleanly, and we're done.
    p.showPage()
    p.save()

    # FileResponse sets the Content-Disposition header so that browsers
    # present the option to save the file.
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename="hello.pdf")


def contact_form(request):
    context = {
        #'error': 'การประมวลผลมีข้อผิดพลาด',
        'success_message': 'การประมวลผลสมบูรณ์แบบ'
    }
    print('method=>', request.method)
    if request.method == 'POST':
        for k in request.POST.keys():
            print(f'\t{k}={request.POST.get(k)}')
        std = Student(
            name=request.POST.get('name'),
            dob=date.fromisoformat(request.POST.get('dob')),
            email=request.POST.get('email')
        )
        std.save()
        return redirect('student_list')
    return render(request, 'myapp/forms/contact_form.html', context)

def contact_form2(request):
    context = {
        #'error': 'การประมวลผลมีข้อผิดพลาด',
        'success_message': 'การประมวลผลสมบูรณ์แบบ'
    }
    print('method=>', request.method)
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
        else:
            context['error'] = 'ไม่สามารถบันทึกข้อมูลของ student ได้'
    context['form'] = form
    return render(request, 'myapp/forms/contact_form.html', context)



class StudentListView(LoginRequiredMixin, ListView):    
    login_url = 'login'
    model = Student
    template_name = 'myapp/student/list.html'
    paginate_by = 20

# Create / Read / Update / Delete (CRUD)
class StudentCreateView(CreateView):
    model = Student
    fields = '__all__'  # ('name', 'dob', 'email')
    template_name = 'myapp/student/create.html'
    success_url = reverse_lazy('student_list')

class StudentReadView(DetailView):
    model = Student
    template_name = 'myapp/student/read.html'

class StudentUpdateView(UpdateView):
    model = Student
    fields = '__all__'  # ('name', 'dob', 'email')
    template_name = 'myapp/student/update.html'
    success_url = reverse_lazy('student_list')

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'myapp/student/delete.html'
    success_url = reverse_lazy('student_list')
    
#part2 tailwind ClassbasedView : CBV / FBV
class LayoutLearningView(LoginRequiredMixin, TemplateView):
    template_name = 'myapp/layout_learning.html'
    login_url = 'login'

class ComponentLearningView(LoginRequiredMixin, TemplateView):
    template_name = 'myapp/component_learning.html'
    login_url = 'login'

class AlpineJSLearningView(LoginRequiredMixin, TemplateView):
    template_name = 'myapp/alpineJS_learning.html'
    login_url = 'login'

#activity view section
class ActivityListView(ListView) : 
    model = Activity
    template_name = 'myapp/quiz/activity_list.html'
    context_object_name = "activities"

class ActivityCreateView(CreateView) :
    model = Activity
    template_name = 'myapp/quiz/activity_create.html'
    form_class = ActivityForm
    #success_url = activity
    #override
    def form_valid(self, form):
        self.object = form.save()
        ####
        return redirect(reverse('activity_list'))
    
    def form_invalid(self, form):
        #over return เมื่อ form เอ๋อ
        return render(self.request, self.template_name, {'form': form}, status=400)

class ActivityDeleteView(DeleteView) :
    model = Activity
    #overide
    def post(self, request, *args,  **kwarges):
        self.object = self.get_object()
        self.object.delete()
        return redirect('activity_list')



class ActivityBuilderView(DetailView):
    model = Activity
    template_name = 'myapp/quiz/activity_builder.html'
    context_object_name = 'activity'

    #override
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['question_form'] = QuestionForm()
        return  context


class QuestionCreateView(CreateView) :
    model = Question
    form_class = QuestionForm
    
    #dispatch จะเป็น function ของ django ที่จะถูกเรียกใช้ ก่อนตัวอื่น
    #โหลดค่าของ activity ที่ส่งมา (activity_id)
    #เก็บไว้ใน self.activity
    

    def dispatch(self, request, *args, **kwargs):
        self.activity = Activity.objects.get(pk=kwargs['activity_id'])
        return super().dispatch(request, *args, **kwargs)
    
    #ใช้ค่า self.activity ตรงนี้ครับ
    def form_valid(self, form):
        q = form.save(commit=False) #ยังไม่อยากบันทึกลง db ทันที
        #activity ที่เป็น primary key จากใน self ที่เราทำตอน dispatch  
        q.activity = self.activity 
        q.save() #บันทึกลงแล้วครับตรงนี้
        ####
        return redirect('activity_builder', pk=self.activity.pk)
    
    def form_invalid(self, form):
        #over return เมื่อ form เอ๋อ
        return render(self.request, 'myapp/quiz/activity_builder.html', {'activity': self.activity, 'form': form}, status=400)


class QuestionDeleteView(DeleteView) :
    model = Question
    #Overide ทำอะไรบางอย่างที่ dev ต้อง
    def post(self, request, *args, **kwargs):
        self.object = self.get_object() # self.object ==> ได้ id มา ไป getObject ของ คำถาม
        activity_id = self.object.activity_id #เก็บค่าไว้
        self.object.delete()
        return redirect("activity_builder", pk=activity_id)

#FBV เพื่อใช้กับ htmx ให้ง่ายขึ้น
def question_detail(request, pk):

    question = get_object_or_404(Question, pk = pk)
    get_token(request)
    choices = question.choices.all().order_by("order","id")
    return render(request, 'myapp/quiz/question_detail.html', {"question": question, "choices": choices})

@require_http_methods(["POST"])
def choice_create(request, question_id):
    print(question_id)
    question = get_object_or_404(Question, pk=question_id)
    
    # print(question)
    #get ค่าจาก form หน้าบ้านเราจ้า
    text = request.POST.get("choice_text")
    is_correct = request.POST.get("is_correct") == "on"
    order = int(request.POST.get("choice_order") or 1)

    Choice.objects.create(question = question, text = text, is_correct = is_correct, order = order)

    choices = question.choices.all()
    return render(request, "myapp/quiz/partials/choice_list.html", {"question": question, "choices": choices})

@require_http_methods(["POST","DELETE"])
def choice_delete(request, choice_id):
    choice = get_object_or_404(Choice, pk = choice_id)
    choice.delete()
    return HttpResponse("")

@require_http_methods(["POST","PATCH"])
def choice_toggle_correct(request, choice_id):
    choice = get_object_or_404(Choice, pk = choice_id)
    choice.is_correct = not choice.is_correct
    choice.save()
    return render(request, "myapp/quiz/partials/choice_row_inner.html", {"choice":choice})


def login(request):
    next_url = request.GET.get('next', None)
    if request.method == 'POST':
        form = MemberLoginForm(request, data=request.POST)
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(f'username={username}, password={password}')
        #if form.is_valid():
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            if next_url:
                return redirect(next_url)
            return redirect('student_list')
    else:
        form = MemberLoginForm()
    return render(request, 'myapp/login.html', {'form': form})

def logout(request):
    auth_logout(request)
    return redirect('student_list')

def register(request):
    if request.method == 'POST':
        form = MemberCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = MemberCreateForm()
    return render(request, 'myapp/register.html', {'form': form})

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_http_methods
from .models import Robot


# แสดงรายการ Robot ทั้งหมด
def robot_list(request):
    robots = Robot.objects.all()
    return render(request, "myapp/robot/list.html", {"robots": robots})


# 66114540724
@require_http_methods(["DELETE"])
def item_delete(request, pk):
    try:
        pk = int(pk)
    except ValueError:
        return HttpResponseBadRequest('รหัสไม่ถูกต้อง')
    if pk not in ITEMS:
        return HttpResponseBadRequest('ไม่พบรายการที่ต้องการลบ')
    del ITEMS[pk]
    return HttpResponse(status=204)
