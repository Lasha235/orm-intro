import csv
from django.core.management.base import BaseCommand
from inventory.models import Product

class Command(BaseCommand):
    help = "Imports products from a CSV file into the database."

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to the CSV file')

    def handle(self, *args, **options):
        csv_file_path = options['csv_file']

        with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            count = 0
            for row in reader:
                Product.objects.create(
                    name=row['name'],
                    description=row['description'],
                    price=float(row['price']),
                    stock=int(row['stock'])
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully imported {count} products.'))
