from django.contrib.auth.models import AbstractUser, User 
from django.db import models

# Create your models here.
class Member(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField()
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    user_permissions = models.ManyToManyField(
        'auth.Permission',
        #verbose_name='user permissions',
        related_name='member_permissions',
        blank=True
    )
    groups = models.ManyToManyField(
        'auth.Group',
        #verbose_name='groups',
        related_name='member_groups',
        blank=True
    )

    def __str__(self):
        return self.email

class Student(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile', blank=True, null=True)
    name = models.CharField(max_length=200)
    dob = models.DateField()
    email = models.EmailField()

    def __str__(self):
        return self.name

class Book(models.Model):
    author = models.ForeignKey(Student, 
                               on_delete=models.DO_NOTHING, 
                               blank=True, 
                               null=True,
                               verbose_name='ผู้แต่ง')  # CASCADE)

    title = models.CharField(max_length=500,
                                verbose_name='ชื่อเรื่อง') 

    price = models.FloatField(default=500.0,
                                verbose_name='ราคา')


    def __str__(self):
        return f'หนังสือเรื่อง{self.title} แต่งโดย{self.author} ราคา {self.price} บาท'

class Course(models.Model):
    students = models.ManyToManyField(Student)

class Profile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.DO_NOTHING)
    picture = models.ImageField(upload_to='profile/')

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class  Meta: # ไม่สร้างตาราง
        abstract = True

class Activity(TimeStampedModel):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    # แสดงใน django admin
    class Meta: 
        ordering = ["-created_at"]
        verbose_name = "กิจกรรม" 
    

class Question(TimeStampedModel):
    activity = models.ForeignKey(
        Activity, 
        related_name = "questions", 
        on_delete= models.CASCADE
        )
    text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta: 
        ordering = ["order", "-created_at"]
        verbose_name = "คำถาม" 

class Choice(TimeStampedModel):
    question = models.ForeignKey(
        Question,
        related_name= "choices",
        on_delete= models.CASCADE
    )
    text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order","id"]
