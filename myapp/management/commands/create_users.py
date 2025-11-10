from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Create a user with a specific username and date of birth'   

    def handle(self, *args, **kwargs):
        user_list = [
            ('tony', 'tony@ubu.ac.th'),
            ('jack', 'jack@ubu.ac.th'),
            ('trump', 'trump@ubu.ac.th'),
        ]
        for username, email in user_list:
            User.objects.create_user(
                username=username,
                email=email,
                password='1234')