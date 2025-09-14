from django.core.management.base import BaseCommand
from django.utils import timezone
from movies.models import ShowTime


class Command(BaseCommand):
    help = 'Deactivate showtimes that have already ended'

    def handle(self, *args, **options):
        now = timezone.now()
        expired_shows = ShowTime.objects.filter(
            start_at__lt=now,
            is_active=True
        )
        
        count = expired_shows.count()
        expired_shows.update(is_active=False)
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully deactivated {count} expired showtimes')
        )






