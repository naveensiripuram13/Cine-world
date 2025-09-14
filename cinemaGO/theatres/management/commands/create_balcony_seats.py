from django.core.management.base import BaseCommand
from theatres.models import Screen, Seat, SeatType


class Command(BaseCommand):
    help = 'Create balcony seats A1-A10 for a specific screen'

    def add_arguments(self, parser):
        parser.add_argument('screen_id', type=int, help='Screen ID to add seats to')
        parser.add_argument('--seat-type', type=str, default='Balcony', help='Seat type name (default: Balcony)')
        parser.add_argument('--price', type=float, default=500.0, help='Price for balcony seats (default: 500.0)')

    def handle(self, *args, **options):
        screen_id = options['screen_id']
        seat_type_name = options['seat_type']
        price = options['price']

        try:
            screen = Screen.objects.get(id=screen_id)
        except Screen.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'Screen with ID {screen_id} does not exist')
            )
            return

        # Get or create seat type
        seat_type, created = SeatType.objects.get_or_create(
            name=seat_type_name,
            defaults={'price': price}
        )
        
        if created:
            self.stdout.write(
                self.style.SUCCESS(f'Created seat type: {seat_type_name} with price {price}')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'Using existing seat type: {seat_type_name} with price {seat_type.price}')
            )

        # Create seats A1 to A10
        seats_created = 0
        for seat_num in range(1, 11):
            seat, created = Seat.objects.get_or_create(
                screen=screen,
                row='A',
                number=seat_num,
                defaults={'seat_type': seat_type}
            )
            if created:
                seats_created += 1
                self.stdout.write(f'Created seat: A{seat_num}')
            else:
                self.stdout.write(f'Seat A{seat_num} already exists')

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {seats_created} balcony seats for {screen}')
        )


