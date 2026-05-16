from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):
    help = 'Moderator gruppasini yaratadi'

    def handle(self, *args, **kwargs):
        group, created = Group.objects.get_or_create(name='Moderator')
        if created:
            self.stdout.write(self.style.SUCCESS('Moderator gruppasi yaratildi!'))
        else:
            self.stdout.write('Moderator gruppasi allaqachon mavjud.')