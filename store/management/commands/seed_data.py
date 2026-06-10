# store/management/commands/seed_data.py

from django.core.management.base import BaseCommand
from store.models import Brand, Product, BlogPost


class Command(BaseCommand):
    help = 'Seeds the database with sample brands, products, and blog posts'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Seeding NauticMotors database...\n')

        # ── Create Brands ──
        brands_data = [
            {'name': 'Yamaha', 'is_official_dealer': True, 'display_order': 1},
            {'name': 'Honda', 'is_official_dealer': False, 'display_order': 2},
            {'name': 'Mercury', 'is_official_dealer': False, 'display_order': 3},
            {'name': 'Suzuki', 'is_official_dealer': False, 'display_order': 4},
            {'name': 'Mariner', 'is_official_dealer': False, 'display_order': 5},
            {'name': 'Tohatsu', 'is_official_dealer': False, 'display_order': 6},
            {'name': 'Evinrude', 'is_official_dealer': False, 'display_order': 7},
            {'name': 'Selva', 'is_official_dealer': False, 'display_order': 8},
        ]

        brands = {}
        for bd in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=bd['name'],
                defaults={
                    'is_official_dealer': bd['is_official_dealer'],
                    'display_order': bd['display_order'],
                }
            )
            brands[bd['name']] = brand
            status = '✅ Created' if created else '⏭  Exists'
            self.stdout.write(f'  {status}: Brand → {brand.name}')

        # ── Create Products ──
        products_data = [
            {
                'brand': 'Yamaha',
                'name': 'Yamaha F15CMHS',
                'model_number': 'F15CMHS',
                'price': 2850,
                'original_price': 3200,
                'horsepower': 15,
                'shaft_length': 'long',
                'steering': 'tiller',
                'starting_system': 'manual',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 37.0,
                'condition': 'new',
                'is_featured': True,
                'features': (
                    "Lightweight 4-stroke engine at only 37 kg\n"
                    "Ultra-reliable recoil start system\n"
                    "Built-in fuel connector compatibility\n"
                    "Low emissions 4-stroke technology\n"
                    "Tiltable for easy storage and transport\n"
                    "6 year manufacturer warranty included"
                ),
                'short_description': (
                    'The Yamaha F15CMHS is a compact, lightweight 15 HP '
                    '4-stroke ideal for small to medium boats.'
                ),
            },
            {
                'brand': 'Honda',
                'name': 'Honda BF20 LHGU',
                'model_number': 'BF20LHGU',
                'price': 3450,
                'original_price': None,
                'horsepower': 20,
                'shaft_length': 'long',
                'steering': 'tiller',
                'starting_system': 'electric',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 55.0,
                'has_power_trim': True,
                'condition': 'new',
                'is_featured': True,
                'features': (
                    "20HP 4-stroke for medium-sized boats\n"
                    "Electric start for effortless operation\n"
                    "Power trim and tilt as standard\n"
                    "Quiet, fuel-efficient Honda engine\n"
                    "Freshwater flushing port included\n"
                    "6 year manufacturer warranty"
                ),
                'short_description': (
                    'The Honda BF20 delivers reliable 20HP performance '
                    'with electric start and power trim.'
                ),
            },
            {
                'brand': 'Mercury',
                'name': 'Mercury 9.9 MH 4-Stroke',
                'model_number': '1F10201FK',
                'price': 1650,
                'original_price': 2100,
                'horsepower': 9,
                'shaft_length': 'short',
                'steering': 'tiller',
                'starting_system': 'manual',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 29.0,
                'condition': 'used',
                'year': 2019,
                'hours_used': 145,
                'is_featured': True,
                'is_on_sale': True,
                'features': (
                    "Well-maintained low-hour engine (145 hrs)\n"
                    "Professionally serviced and inspected\n"
                    "Ideal for small fishing boats and dinghies\n"
                    "Lightweight at only 29 kg\n"
                    "Tiller handle for direct, responsive control\n"
                    "12 month warranty included"
                ),
                'short_description': (
                    'Well-maintained Mercury 9.9HP used motor, '
                    'professionally serviced with only 145 hours.'
                ),
            },
            {
                'brand': 'Suzuki',
                'name': 'Suzuki DF60AVT',
                'model_number': 'DF60AVT',
                'price': 7200,
                'original_price': None,
                'horsepower': 60,
                'shaft_length': 'long',
                'steering': 'remote',
                'starting_system': 'electric',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 99.0,
                'has_power_trim': True,
                'cylinders': 3,
                'condition': 'new',
                'is_featured': True,
                'features': (
                    "Powerful 60HP 3-cylinder 4-stroke\n"
                    "Remote control with steering wheel compatible\n"
                    "Power trim and tilt system\n"
                    "Lean burn control for fuel efficiency\n"
                    "Suzuki Selective Rotation (counter-rotating)\n"
                    "10 year Suzuki warranty"
                ),
                'short_description': (
                    'The Suzuki DF60AVT offers 60HP reliability '
                    'with industry-leading 10 year warranty.'
                ),
            },
            {
                'brand': 'Yamaha',
                'name': 'Yamaha F4BMHS',
                'model_number': 'F4BMHS',
                'price': 1290,
                'original_price': None,
                'horsepower': 4,
                'shaft_length': 'short',
                'steering': 'tiller',
                'starting_system': 'manual',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 19.0,
                'condition': 'new',
                'is_featured': False,
                'features': (
                    "Ultra-compact 4HP 4-stroke engine\n"
                    "Extremely lightweight at 19 kg\n"
                    "Perfect for inflatables and tenders\n"
                    "Simple and reliable recoil start\n"
                    "Low fuel consumption\n"
                    "6 year Yamaha warranty"
                ),
                'short_description': (
                    'The Yamaha F4BMHS is perfect for inflatables '
                    'and small tenders — ultra-light at 19 kg.'
                ),
            },
            {
                'brand': 'Tohatsu',
                'name': 'Tohatsu MFS6DS',
                'model_number': 'MFS6DS',
                'price': 1180,
                'original_price': 1380,
                'horsepower': 6,
                'shaft_length': 'short',
                'steering': 'tiller',
                'starting_system': 'manual',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 24.0,
                'condition': 'new',
                'is_on_sale': True,
                'features': (
                    "Reliable 6HP 4-stroke Tohatsu engine\n"
                    "Lightweight and portable at 24 kg\n"
                    "Built-in 1L fuel tank\n"
                    "Simple tiller control\n"
                    "Low noise and emissions\n"
                    "6 year warranty"
                ),
                'short_description': (
                    'Tohatsu MFS6DS — reliable 6HP 4-stroke, '
                    'lightweight and built-in fuel tank.'
                ),
            },
            {
                'brand': 'Honda',
                'name': 'Honda BF50 DRTHU',
                'model_number': 'BF50DRTHU',
                'price': 6800,
                'original_price': None,
                'horsepower': 50,
                'shaft_length': 'long',
                'steering': 'remote',
                'starting_system': 'electric',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'has_power_trim': True,
                'cylinders': 3,
                'weight_kg': 92.0,
                'condition': 'new',
                'is_featured': False,
                'features': (
                    "50HP 3-cylinder Honda 4-stroke\n"
                    "Remote control helm compatible\n"
                    "Electric start with power trim and tilt\n"
                    "Honda's BLAST (Boosted Low Speed Torque)\n"
                    "Programmed Fuel Injection (PGM-FI)\n"
                    "6 year Honda warranty"
                ),
                'short_description': (
                    'Honda BF50 — 50HP power with Honda\'s '
                    'legendary reliability and fuel injection.'
                ),
            },
            {
                'brand': 'Mercury',
                'name': 'Mercury F15 ELH EFI',
                'model_number': '1F15201FK',
                'price': 2200,
                'original_price': 2650,
                'horsepower': 15,
                'shaft_length': 'long',
                'steering': 'tiller',
                'starting_system': 'electric',
                'fuel_type': 'petrol4',
                'stroke': '4',
                'weight_kg': 45.0,
                'condition': 'used',
                'year': 2021,
                'hours_used': 68,
                'is_on_sale': True,
                'is_featured': False,
                'features': (
                    "Near-new condition with only 68 hours\n"
                    "Electric start for easy operation\n"
                    "EFI for reliable cold starts\n"
                    "Long shaft for standard transoms\n"
                    "Full service history available\n"
                    "12 month warranty included"
                ),
                'short_description': (
                    'Nearly new Mercury 15HP with electric start, '
                    'EFI and only 68 hours. Excellent condition.'
                ),
            },
        ]

        for pd in products_data:
            brand = brands[pd.pop('brand')]
            product, created = Product.objects.get_or_create(
                name=pd['name'],
                defaults={
                    'brand': brand,
                    **{k: v for k, v in pd.items() if v is not None}
                }
            )
            status = '✅ Created' if created else '⏭  Exists'
            self.stdout.write(
                f'  {status}: Product → {product.name} '
                f'({product.horsepower}HP, €{product.price})'
            )

        # ── Create Blog Posts ──
        posts_data = [
            {
                'title': 'How to Choose the Right Shaft Length',
                'excerpt': (
                    'Not sure whether you need a short, long, or extra-long shaft? '
                    'This guide explains exactly how to measure your transom height '
                    'and pick the perfect shaft length for your boat.'
                ),
                'content': (
                    'Choosing the right shaft length is one of the most important '
                    'decisions when buying an outboard motor. Get it wrong and your '
                    'motor won\'t perform properly — or worse, it won\'t fit at all.\n\n'
                    'How to Measure Your Transom\n\n'
                    'Stand behind your boat and measure from the very TOP of the '
                    'transom straight down to the waterline. This is your transom '
                    'height in centimetres. This measurement determines which shaft '
                    'length you need.\n\n'
                    'Short Shaft (15" / 38 cm)\n\n'
                    'A short shaft suits boats with a transom height of 38 to 43 cm. '
                    'This is common on small dinghies, lightweight inflatables, '
                    'and some older aluminium boats. If in doubt, measure twice.\n\n'
                    'Long Shaft (20" / 51 cm)\n\n'
                    'The long shaft is by far the most common for modern leisure '
                    'boats, fishing boats, and RIBs. Suits transoms of 43 to 56 cm. '
                    'If you\'re unsure, this is usually the safe choice.\n\n'
                    'Extra Long Shaft (25" / 63 cm)\n\n'
                    'Extra long shafts are needed for larger boats, pontoons, and '
                    'vessels with high transoms of 56 to 70 cm. Also common on '
                    'some offshore boats where extra depth is needed.\n\n'
                    'The Most Common Mistake\n\n'
                    'Most buyers assume they need a short shaft. In reality, the '
                    'LONG shaft (20") is the most common for standard leisure and '
                    'fishing boats. Always measure before ordering.\n\n'
                    'Still not sure? Send us a WhatsApp message with your boat '
                    'type and transom measurement — we\'ll advise you in minutes.'
                ),
            },
            {
                'title': 'Tiller vs Remote Control: Which Steering is Right for You?',
                'excerpt': (
                    'Understanding the difference between tiller handle and remote '
                    'control steering is essential when buying an outboard motor. '
                    'Here\'s a complete breakdown to help you decide.'
                ),
                'content': (
                    'One of the first questions when choosing an outboard motor is: '
                    'tiller handle or remote control? Both have their advantages '
                    'depending on your boat type and how you use it.\n\n'
                    'What is a Tiller Handle?\n\n'
                    'A tiller handle is a lever attached directly to the motor. '
                    'You steer the boat by physically turning the motor with the '
                    'handle, and the throttle is built into the handle as a twist '
                    'grip. Simple, lightweight, and very reliable.\n\n'
                    'Best for: Small boats, inflatables, dinghies, fishing tenders, '
                    'kayaks with motors, and anyone who sits at the back of the boat.\n\n'
                    'What is Remote Control Steering?\n\n'
                    'Remote control means the motor is connected to a steering '
                    'wheel (or helm) mounted elsewhere on the boat, typically at '
                    'a dashboard or helm station. The throttle is a separate lever. '
                    'The driver sits away from the motor.\n\n'
                    'Best for: Larger boats with a helm station, cabin cruisers, '
                    'sport boats, and any vessel where the driver is positioned '
                    'far from the motor.\n\n'
                    'Which Should You Choose?\n\n'
                    'Choose tiller if: your boat is under 5 metres, you sit at '
                    'the stern, or you want simplicity and low cost.\n\n'
                    'Choose remote if: your boat has a helm station, you need '
                    'to stand or sit far from the motor, or you have a larger '
                    'more powerful engine above 30HP.\n\n'
                    'Questions? Our team can advise you based on your specific '
                    'boat. Contact us via WhatsApp or the contact form.'
                ),
            },
            {
                'title': 'How Much Horsepower Do I Need? Complete HP Guide',
                'excerpt': (
                    'One of the most common questions when buying an outboard is: '
                    'how much HP do I need? This guide walks you through everything '
                    'you need to know to choose the right power for your boat.'
                ),
                'content': (
                    'Getting the right horsepower is crucial. Too little and your '
                    'boat won\'t reach its potential. Too much and you risk '
                    'damaging your boat and wasting fuel.\n\n'
                    'The Golden Rule\n\n'
                    'A common starting point is 1 to 2 HP per 100 kg of total '
                    'loaded weight (boat + engine + passengers + gear). But this '
                    'is just a guide — boat type, hull shape, and usage matter too.\n\n'
                    'By Boat Type\n\n'
                    '2 to 6 HP: Inflatable tenders, small dinghies, kayaks with '
                    'motors, punt boats. These light boats only need a small motor '
                    'to reach adequate speeds.\n\n'
                    '6 to 20 HP: Small aluminium fishing boats, RIBs under 4m, '
                    'lightweight fibreglass boats. Good balance of power and economy.\n\n'
                    '20 to 60 HP: Mid-size leisure boats, fishing boats 4 to 6m, '
                    'ski boats, day cruisers. This range covers the majority of '
                    'recreational boating.\n\n'
                    '60 to 150 HP: Larger sport boats, cabin boats, offshore '
                    'fishing boats. Requires proper installation and steering.\n\n'
                    '150 HP and above: Large performance boats, commercial vessels. '
                    'Often twin-engine setups for high-speed offshore work.\n\n'
                    'Always Check Your Boat\'s Capacity Plate\n\n'
                    'Your boat has a maximum HP rating on its capacity plate. '
                    'Never exceed this rating — it\'s there for safety reasons.\n\n'
                    'Need personalised advice? Tell us your boat length, weight, '
                    'and usage and we\'ll recommend the perfect motor.'
                ),
            },
        ]

        for post_data in posts_data:
            post, created = BlogPost.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'excerpt': post_data['excerpt'],
                    'content': post_data['content'],
                    'is_published': True,
                }
            )
            status = '✅ Created' if created else '⏭  Exists'
            self.stdout.write(f'  {status}: Blog → {post.title[:50]}')

        self.stdout.write(
            self.style.SUCCESS(
                '\n✅ Database seeded successfully!\n'
                '   Visit http://127.0.0.1:8000 to see your site.\n'
                '   Visit http://127.0.0.1:8000/admin to manage content.\n'
            )
        )