from django.core.management.base import BaseCommand
from service.models import (
    User, ServiceCategory, VendorProfile, BrandServiceCenter
)


class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...\n')

        # ─── Service Categories ───────────────────────────
        categories_data = [
            ('Plumbing', 'plumbing', 'Pipe repair, leak fixing, bathroom fitting', 'fas fa-faucet'),
            ('Electrical', 'electrical', 'Wiring, switch repair, electrical installations', 'fas fa-bolt'),
            ('AC Repair', 'ac-repair', 'AC servicing, gas refill, installation', 'fas fa-snowflake'),
            ('Appliance Repair', 'appliance-repair', 'Washing machine, refrigerator, microwave repair', 'fas fa-tools'),
            ('Carpentry', 'carpentry', 'Furniture repair, door fixing, woodwork', 'fas fa-hammer'),
            ('Painting', 'painting', 'Interior and exterior painting services', 'fas fa-paint-roller'),
            ('Cleaning', 'cleaning', 'Deep cleaning, sanitization, pest control', 'fas fa-broom'),
            ('Roofing', 'roofing', 'Roof repair, waterproofing, leak sealing', 'fas fa-home'),
            ('Water Purifier Repair', 'water-purifier', 'RO, UV, and gravity purifier servicing and filter replacement', 'fas fa-tint'),
            ('CCTV & Security', 'cctv-security', 'CCTV installation, intercom systems, smart lock setup', 'fas fa-video'),
            ('Pest Control', 'pest-control', 'Termite treatment, cockroach, mosquito, and rodent control', 'fas fa-bug'),
            ('Interior Design', 'interior-design', 'Home staging, modular kitchen, false ceiling, and space planning', 'fas fa-couch'),
        ]

        categories = {}
        for name, slug, desc, icon in categories_data:
            cat, created = ServiceCategory.objects.get_or_create(
                slug=slug,
                defaults={'name': name, 'description': desc, 'icon': icon}
            )
            categories[slug] = cat
            status = 'created' if created else 'exists'
            self.stdout.write(f'  Category: {name} [{status}]')

        # ─── Admin User ───────────────────────────────────
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@fixconnect.com',
                password='admin123',
                role='admin',
                first_name='Admin',
                last_name='User',
                city='Mumbai',
            )
            self.stdout.write('  Admin user: admin / admin123 [created]')
        else:
            self.stdout.write('  Admin user: admin [exists]')

        # ─── Sample Customer ─────────────────────────────
        customers_data = [
            ('customer1', 'Rahul', 'Sharma', 'customer1@example.com', '9876543210', 'Mumbai', 'Andheri West'),
            ('customer2', 'Priya', 'Nair', 'customer2@example.com', '9876543211', 'Bangalore', 'Koramangala'),
            ('customer3', 'Arjun', 'Gupta', 'customer3@example.com', '9876543212', 'Delhi', 'Saket'),
        ]
        for uname, fname, lname, email, phone, city, area in customers_data:
            if not User.objects.filter(username=uname).exists():
                User.objects.create_user(
                    username=uname, email=email, password='customer123',
                    role='customer', first_name=fname, last_name=lname,
                    phone=phone, city=city, area=area,
                )
                self.stdout.write(f'  Customer: {uname} / customer123 [created]')
            else:
                self.stdout.write(f'  Customer: {uname} [exists]')

        # ─── Sample Vendors ──────────────────────────────
        vendors_data = [
            ('vendor1', 'Ravi', 'Kumar', 'RK Plumbing Solutions', 'Expert plumbing services for residential and commercial properties. 15+ years of trusted service.', 15, 350, 'Mumbai', 'Bandra', ['plumbing'], True),
            ('vendor2', 'Suresh', 'Patel', 'SP Electrical Works', 'Certified electrician providing safe and reliable electrical solutions for homes and offices.', 12, 400, 'Mumbai', 'Powai', ['electrical'], True),
            ('vendor3', 'Amit', 'Singh', 'CoolAir AC Services', 'Specialized in all brands of AC repair, servicing, and installation.', 8, 500, 'Delhi', 'Dwarka', ['ac-repair', 'appliance-repair'], True),
            ('vendor4', 'Manoj', 'Verma', 'HomeFixAll', 'Multi-skilled technician for all your home repair needs.', 10, 300, 'Bangalore', 'Whitefield', ['carpentry', 'plumbing', 'painting'], False),
            ('vendor5', 'Deepak', 'Joshi', 'CleanStar Services', 'Professional deep cleaning and sanitization services.', 5, 250, 'Mumbai', 'Juhu', ['cleaning'], True),
            ('vendor6', 'Vikram', 'Rao', 'AquaPure Systems', 'Water purifier installation, repair, and annual maintenance contracts for all major brands.', 7, 350, 'Hyderabad', 'Gachibowli', ['water-purifier', 'plumbing'], True),
            ('vendor7', 'Sanjay', 'Mishra', 'SecureVision Technologies', 'End-to-end CCTV and smart home security solutions — installation, wiring, and monitoring setup.', 9, 600, 'Pune', 'Kothrud', ['cctv-security', 'electrical'], True),
            ('vendor8', 'Rajesh', 'Nair', 'GreenShield Pest Solutions', 'Eco-friendly pest control for homes, offices, and commercial spaces. Annual contracts available.', 11, 450, 'Chennai', 'Anna Nagar', ['pest-control', 'cleaning'], True),
            ('vendor9', 'Arif', 'Khan', 'EliteInteriors Studio', 'Complete interior design and renovation services — modular kitchens, wardrobes, false ceilings, and more.', 14, 800, 'Bangalore', 'Indiranagar', ['interior-design', 'carpentry', 'painting'], True),
            ('vendor10', 'Pranav', 'Deshmukh', 'CoolBreeze HVAC', 'Expert AC & HVAC servicing for residential and commercial establishments. All brands supported.', 6, 550, 'Pune', 'Hinjewadi', ['ac-repair'], True),
            ('vendor11', 'Karthik', 'Iyer', 'BrightSpark Electricals', 'Licensed electrical contractor specializing in home rewiring, panel upgrades, and smart switches.', 13, 500, 'Chennai', 'T. Nagar', ['electrical', 'cctv-security'], True),
            ('vendor12', 'Nitin', 'Agarwal', 'WoodCraft Masters', 'Premium carpentry and woodwork — custom furniture, modular storage, and restoration.', 18, 700, 'Delhi', 'Hauz Khas', ['carpentry', 'interior-design'], True),
            ('vendor13', 'Sunil', 'Thakur', 'RoofGuard Waterproofing', 'Specialist in terrace waterproofing, wall dampness treatment, and structural leak repairs.', 10, 400, 'Kolkata', 'Salt Lake', ['roofing', 'painting'], True),
            ('vendor14', 'Aakash', 'Mehta', 'QuickFix Appliances', 'Multi-brand appliance repair — washing machines, refrigerators, microwaves, and dishwashers.', 8, 350, 'Ahmedabad', 'Satellite', ['appliance-repair', 'water-purifier'], True),
            ('vendor15', 'Farhan', 'Shaikh', 'UrbanClean Pro', 'Premium deep cleaning, sofa shampooing, kitchen degreasing, and move-in/move-out cleaning.', 4, 300, 'Jaipur', 'Malviya Nagar', ['cleaning', 'pest-control'], False),
        ]

        for uname, fname, lname, bname, desc, exp, rate, city, area, svc_slugs, verified in vendors_data:
            if not User.objects.filter(username=uname).exists():
                user = User.objects.create_user(
                    username=uname, email=f'{uname}@example.com', password='vendor123',
                    role='vendor', first_name=fname, last_name=lname,
                    phone='98765' + uname[-1] * 5, city=city, area=area,
                )
                profile = VendorProfile.objects.create(
                    user=user, business_name=bname, description=desc,
                    experience_years=exp, hourly_rate=rate, is_verified=verified,
                )
                for s in svc_slugs:
                    if s in categories:
                        profile.services.add(categories[s])
                self.stdout.write(f'  Vendor: {uname} / vendor123 [{bname}] [created]')
            else:
                self.stdout.write(f'  Vendor: {uname} [exists]')

        # ─── Brand Service Centers ────────────────────────
        brands_data = [
            ('LG', 'lg', 'LG Electronics official service center for TVs, ACs, refrigerators, and washing machines.', '1800-315-9999', 'lg.service@lg.com', 'https://www.lg.com/in/support', 'Mumbai', ['ac-repair', 'appliance-repair']),
            ('Samsung', 'samsung', 'Samsung Electronics authorized service center for all Samsung appliances and electronics.', '1800-407-267864', 'support@samsung.com', 'https://www.samsung.com/in/support', 'Delhi', ['ac-repair', 'appliance-repair']),
            ('Daikin', 'daikin', 'Daikin Industries official service for air conditioning systems.', '1800-209-1616', 'service@daikin.com', 'https://www.daikin.co.in', 'Bangalore', ['ac-repair']),
            ('Voltas', 'voltas', 'Voltas official service center — ACs, air coolers, and commercial refrigeration.', '1800-266-4555', 'care@voltas.com', 'https://www.voltas.com', 'Mumbai', ['ac-repair']),
            ('Whirlpool', 'whirlpool', 'Whirlpool India authorized service center for refrigerators, washing machines, microwaves, and ACs.', '1800-208-1800', 'care@whirlpool.com', 'https://www.whirlpoolindia.com/support', 'Pune', ['appliance-repair', 'ac-repair']),
            ('Haier', 'haier', 'Haier India official service network for ACs, refrigerators, washing machines, and water heaters.', '1800-102-9999', 'service@haier.com', 'https://www.haierindia.com/support', 'Hyderabad', ['appliance-repair', 'ac-repair']),
            ('Bosch', 'bosch', 'Bosch Home Appliances authorized service — washing machines, dishwashers, refrigerators, and ovens.', '1800-266-1880', 'support@bosch-home.in', 'https://www.bosch-home.in/support', 'Chennai', ['appliance-repair']),
            ('Godrej', 'godrej', 'Godrej Appliances official service center for refrigerators, washing machines, ACs, and security solutions.', '1800-209-5511', 'care@godrej.com', 'https://www.godrejappliances.com/support', 'Mumbai', ['appliance-repair', 'ac-repair', 'cctv-security']),
            ('Panasonic', 'panasonic', 'Panasonic India authorized service center for ACs, TVs, washing machines, and kitchen appliances.', '1800-103-1333', 'support@panasonic.co.in', 'https://www.panasonic.com/in/support', 'Delhi', ['appliance-repair', 'ac-repair']),
            ('Blue Star', 'blue-star', 'Blue Star official service center — commercial and residential air conditioning, water purifiers, and coolers.', '1800-209-1177', 'customercare@bluestarindia.com', 'https://www.bluestarindia.com/support', 'Bangalore', ['ac-repair', 'water-purifier']),
            ('Carrier', 'carrier', 'Carrier Midea India authorized service for residential and commercial HVAC systems.', '1800-120-9009', 'service@carriermidea.com', 'https://www.carrierenterprise.com', 'Kolkata', ['ac-repair']),
            ('Hitachi', 'hitachi', 'Hitachi India official service center for ACs, refrigerators, and washing machines.', '1800-102-6633', 'care@hitachi-india.com', 'https://www.hitachihomeappliances.com/in/support', 'Ahmedabad', ['ac-repair', 'appliance-repair']),
        ]

        for bname, slug, desc, phone, email, website, city, svc_slugs in brands_data:
            brand, created = BrandServiceCenter.objects.get_or_create(
                slug=slug,
                defaults={
                    'brand_name': bname, 'description': desc, 'phone': phone,
                    'email': email, 'website': website, 'city': city,
                }
            )
            if created:
                for s in svc_slugs:
                    if s in categories:
                        brand.services.add(categories[s])
            status = 'created' if created else 'exists'
            self.stdout.write(f'  Brand: {bname} [{status}]')

        self.stdout.write(self.style.SUCCESS('\nDatabase seeded successfully!'))
        self.stdout.write(self.style.SUCCESS('   Credentials:'))
        self.stdout.write(self.style.SUCCESS('   Admin:    admin / admin123'))
        self.stdout.write(self.style.SUCCESS('   Customers: customer1-3 / customer123'))
        self.stdout.write(self.style.SUCCESS('   Vendors:  vendor1-15 / vendor123'))
