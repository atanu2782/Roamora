from django.core.management.base import BaseCommand
from django.utils.text import slugify
from destinations.models import Destination
from tours.models import Tour, TourCategory

DESTINATIONS = [
    ('Gangtok', 'Himalayan city escapes and scenic monasteries', 'Discover mountain views, monasteries and peaceful Himalayan landscapes.', 14999),
    ('Darjeeling', 'Tea gardens, toy train and mountain views', 'Explore tea estates, heritage charm and beautiful Himalayan viewpoints.', 16199),
    ('Sikkim', 'Lakes, mountains and Himalayan adventures', 'Travel through dramatic mountain landscapes and unforgettable high-altitude scenery.', 17399),
    ('North Sikkim', 'Snow valleys and high-altitude adventure', 'Experience alpine valleys, mountain roads and spectacular snow landscapes.', 24999),
    ('Jaipur', 'Royal palaces and Rajasthan heritage', 'Explore forts, palaces, markets and the colourful culture of the Pink City.', 17999),
    ('Kerala', 'Backwaters, beaches and relaxed escapes', 'Enjoy tranquil backwaters, green landscapes and a slow-paced holiday.', 21499),
    ('Goa', 'Beaches, sunsets and coastal holidays', 'Relax by the sea and explore lively beaches, food and coastal culture.', 19499),
    ('Kashmir', 'Valleys, lakes and mountain beauty', 'Discover famous valleys, lakes and some of India’s most dramatic scenery.', 29999),
    ('Manali', 'Mountain adventure and cool weather', 'Enjoy mountain views, local culture and adventure in the Himalayas.', 18499),
    ('Meghalaya', 'Waterfalls, caves and living bridges', 'Explore lush hills, waterfalls and unique natural landscapes.', 22999),
    ('Ladakh', 'High passes and Himalayan road trips', 'Experience dramatic high-altitude deserts, lakes and mountain roads.', 32999),
]

class Command(BaseCommand):
    help = 'Create default Roamora destinations and travel packages. Safe to run multiple times.'

    def handle(self, *args, **options):
        category, _ = TourCategory.objects.get_or_create(name='Holiday Packages', defaults={'slug': 'holiday-packages'})
        created_destinations = 0
        created_tours = 0
        for index, (name, tagline, description, price) in enumerate(DESTINATIONS, start=1):
            slug = slugify(name)
            destination, created = Destination.objects.get_or_create(
                slug=slug,
                defaults={
                    'name': name,
                    'tagline': tagline,
                    'description': description,
                    'featured': index <= 6,
                    'active': True,
                }
            )
            if created:
                created_destinations += 1
            tour, tour_created = Tour.objects.get_or_create(
                slug=f'{slug}-holiday',
                defaults={
                    'destination': destination,
                    'category': category,
                    'title': f'{name} Holiday Package',
                    'short_description': tagline,
                    'description': description,
                    'nights': 4 if name not in ('North Sikkim', 'Ladakh') else 6,
                    'price': price,
                    'featured': index <= 6,
                    'active': True,
                }
            )
            if tour_created:
                created_tours += 1
        self.stdout.write(self.style.SUCCESS(
            f'Seed complete: {created_destinations} destinations and {created_tours} tours created.'
        ))
