import os
import logging
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy import select, text

from models import Base, Yacht

logger = logging.getLogger(__name__)

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql+asyncpg://yacht_user:yacht_password@localhost:5432/yacht_rental",
)

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    pool_timeout=30,
    pool_recycle=1800,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


SAMPLE_YACHTS = [
    {
        "name": "Azure Horizon",
        "slug": "azure-horizon",
        "type": "Motor Yacht",
        "description": (
            "The Azure Horizon is a pinnacle of modern naval engineering — a sleek, powerful motor yacht "
            "that combines breathtaking speed with unrivalled luxury. Her expansive sun deck, Jacuzzi, and "
            "panoramic saloon make her the perfect vessel for Mediterranean cruising or Caribbean escapes. "
            "With a dedicated crew of 6, every detail is attended to with quiet professionalism."
        ),
        "capacity": 12,
        "length_ft": 112.0,
        "year_built": 2021,
        "price_per_day": 18500.00,
        "location": "Monaco, France",
        "images": [
            "https://picsum.photos/seed/azure-horizon-1/1200/800",
            "https://picsum.photos/seed/azure-horizon-2/1200/800",
            "https://picsum.photos/seed/azure-horizon-3/1200/800",
            "https://picsum.photos/seed/azure-horizon-4/1200/800",
        ],
        "amenities": [
            "Jacuzzi",
            "Sun Deck",
            "Flybridge",
            "Jet Skis",
            "Snorkeling Gear",
            "Satellite TV",
            "Premium Sound System",
            "Full Bar",
            "Air Conditioning",
            "Wi-Fi",
            "Chef on Board",
            "Crew of 6",
        ],
        "specs": {
            "beam_ft": 24.0,
            "draft_ft": 6.5,
            "max_speed_knots": 28,
            "cruise_speed_knots": 22,
            "engines": "2x MTU 2,400 HP",
            "cabins": 5,
            "bathrooms": 5,
            "fuel_capacity_liters": 18000,
            "range_nm": 900,
            "flag": "Cayman Islands",
            "builder": "Sunseeker",
            "hull_material": "Fiberglass",
        },
        "rating": 4.9,
        "review_count": 47,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Celestial Wind",
        "slug": "celestial-wind",
        "type": "Sailing Yacht",
        "description": (
            "Celestial Wind is an award-winning sailing yacht that captures the romance of the open sea. "
            "Her towering carbon-fibre mast and responsive hull make her a dream to sail, while her interior "
            "rivals the finest boutique hotels. Ideal for those who wish to experience the raw thrill of wind-powered "
            "travel without sacrificing comfort. Accommodates up to 8 guests across 4 elegantly appointed cabins."
        ),
        "capacity": 8,
        "length_ft": 78.0,
        "year_built": 2019,
        "price_per_day": 8200.00,
        "location": "Palma de Mallorca, Spain",
        "images": [
            "https://picsum.photos/seed/celestial-wind-1/1200/800",
            "https://picsum.photos/seed/celestial-wind-2/1200/800",
            "https://picsum.photos/seed/celestial-wind-3/1200/800",
            "https://picsum.photos/seed/celestial-wind-4/1200/800",
        ],
        "amenities": [
            "Carbon Fibre Mast",
            "Furling Spinnaker",
            "Hydraulic Furling Systems",
            "Diving Equipment",
            "Paddleboards",
            "Satellite Communications",
            "Air Conditioning",
            "Wine Cellar",
            "Professional Crew of 3",
            "Wi-Fi",
            "Autopilot",
            "Chart Plotter",
        ],
        "specs": {
            "beam_ft": 20.5,
            "draft_ft": 9.0,
            "max_speed_knots": 16,
            "cruise_speed_knots": 10,
            "engines": "1x Volvo Penta 150 HP",
            "cabins": 4,
            "bathrooms": 4,
            "fuel_capacity_liters": 3000,
            "range_nm": 3000,
            "flag": "Malta",
            "builder": "Oyster Yachts",
            "hull_material": "GRP Epoxy",
        },
        "rating": 4.8,
        "review_count": 62,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Poseidon's Reign",
        "slug": "poseidons-reign",
        "type": "Superyacht",
        "description": (
            "Poseidon's Reign stands as one of the most iconic superyachts in the world. Stretching an impressive "
            "180 feet, she offers seven staterooms, a beach club, helipad, and a gymnasium. Her interior by a "
            "renowned Italian design house blends Art Deco inspiration with contemporary luxury. A permanent crew "
            "of 14 ensures unmatched service for up to 14 guests. The ultimate statement of maritime prestige."
        ),
        "capacity": 14,
        "length_ft": 180.0,
        "year_built": 2022,
        "price_per_day": 65000.00,
        "location": "Antibes, France",
        "images": [
            "https://picsum.photos/seed/poseidons-reign-1/1200/800",
            "https://picsum.photos/seed/poseidons-reign-2/1200/800",
            "https://picsum.photos/seed/poseidons-reign-3/1200/800",
            "https://picsum.photos/seed/poseidons-reign-4/1200/800",
        ],
        "amenities": [
            "Helipad",
            "Beach Club",
            "Gymnasium",
            "Spa & Massage Room",
            "Cinema Room",
            "Multiple Jacuzzis",
            "Tender Garage (3 tenders)",
            "Submarine",
            "Wine Cellar",
            "Gourmet Chef",
            "Crew of 14",
            "Starlink Internet",
            "Stabilisers",
            "Zero Speed Stabilisers",
        ],
        "specs": {
            "beam_ft": 34.0,
            "draft_ft": 9.8,
            "max_speed_knots": 17,
            "cruise_speed_knots": 14,
            "engines": "2x MTU 4,000 HP",
            "cabins": 7,
            "bathrooms": 9,
            "fuel_capacity_liters": 85000,
            "range_nm": 4500,
            "flag": "Cayman Islands",
            "builder": "Lürssen",
            "hull_material": "Steel / Aluminium",
        },
        "rating": 5.0,
        "review_count": 18,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Turquoise Dream",
        "slug": "turquoise-dream",
        "type": "Catamaran",
        "description": (
            "Turquoise Dream is a modern luxury catamaran purpose-built for island-hopping adventures. "
            "Her wide, stable platform provides enormous deck space for relaxation, while her twin hulls "
            "guarantee a smooth passage even in choppy waters. With four spacious guest cabins and a magnificent "
            "saloon that opens fully to the sea, she is perfect for families or groups seeking comfort and fun."
        ),
        "capacity": 10,
        "length_ft": 62.0,
        "year_built": 2020,
        "price_per_day": 6800.00,
        "location": "Mykonos, Greece",
        "images": [
            "https://picsum.photos/seed/turquoise-dream-1/1200/800",
            "https://picsum.photos/seed/turquoise-dream-2/1200/800",
            "https://picsum.photos/seed/turquoise-dream-3/1200/800",
            "https://picsum.photos/seed/turquoise-dream-4/1200/800",
        ],
        "amenities": [
            "Trampoline Nets",
            "Flybridge",
            "Snorkeling & Diving Gear",
            "Paddleboards",
            "Kayaks",
            "Waterslide",
            "BBQ Grill",
            "Air Conditioning",
            "Wi-Fi",
            "Cockpit Dining",
            "Crew of 2",
            "Solar Panels",
        ],
        "specs": {
            "beam_ft": 30.0,
            "draft_ft": 4.5,
            "max_speed_knots": 14,
            "cruise_speed_knots": 9,
            "engines": "2x Yanmar 80 HP",
            "cabins": 4,
            "bathrooms": 4,
            "fuel_capacity_liters": 1800,
            "range_nm": 800,
            "flag": "Greece",
            "builder": "Fountaine Pajot",
            "hull_material": "Fibreglass",
        },
        "rating": 4.7,
        "review_count": 89,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Obsidian Arrow",
        "slug": "obsidian-arrow",
        "type": "Sport Motor Yacht",
        "description": (
            "Built for pure exhilaration, Obsidian Arrow is a high-performance sport yacht that cuts through "
            "the water at remarkable speed. Her aggressive stance and jet-black hull are matched by a refined "
            "interior featuring Italian leather, carbon-fibre accents and the latest entertainment technology. "
            "Perfect for day charters along the Côte d'Azur or quick getaways to exclusive anchorages."
        ),
        "capacity": 6,
        "length_ft": 55.0,
        "year_built": 2023,
        "price_per_day": 9500.00,
        "location": "Saint-Tropez, France",
        "images": [
            "https://picsum.photos/seed/obsidian-arrow-1/1200/800",
            "https://picsum.photos/seed/obsidian-arrow-2/1200/800",
            "https://picsum.photos/seed/obsidian-arrow-3/1200/800",
            "https://picsum.photos/seed/obsidian-arrow-4/1200/800",
        ],
        "amenities": [
            "Sports Flybridge",
            "Jet Ski",
            "Wakeboard",
            "Premium Bose Sound System",
            "LED Lighting",
            "Swim Platform",
            "Air Conditioning",
            "Espresso Machine",
            "Wi-Fi",
            "Experienced Captain",
        ],
        "specs": {
            "beam_ft": 16.0,
            "draft_ft": 4.0,
            "max_speed_knots": 42,
            "cruise_speed_knots": 32,
            "engines": "2x Volvo Penta IPS 1350",
            "cabins": 2,
            "bathrooms": 2,
            "fuel_capacity_liters": 4000,
            "range_nm": 400,
            "flag": "France",
            "builder": "Riva",
            "hull_material": "Fiberglass",
        },
        "rating": 4.8,
        "review_count": 34,
        "is_available": True,
        "is_featured": False,
    },
    {
        "name": "Seraphina",
        "slug": "seraphina",
        "type": "Classic Sailing Yacht",
        "description": (
            "Seraphina is a lovingly restored classic ketch that evokes a golden age of seafaring elegance. "
            "Her gleaming teak decks, varnished mahogany brightwork and traditional canvas sails create an "
            "atmosphere unlike any modern vessel. Below decks, she has been thoughtfully modernised to ensure "
            "every comfort, blending heritage aesthetics with contemporary convenience. An unforgettable charter experience."
        ),
        "capacity": 6,
        "length_ft": 68.0,
        "year_built": 1987,
        "price_per_day": 4500.00,
        "location": "Dubrovnik, Croatia",
        "images": [
            "https://picsum.photos/seed/seraphina-1/1200/800",
            "https://picsum.photos/seed/seraphina-2/1200/800",
            "https://picsum.photos/seed/seraphina-3/1200/800",
            "https://picsum.photos/seed/seraphina-4/1200/800",
        ],
        "amenities": [
            "Teak Decks",
            "Traditional Ketch Rig",
            "Vintage Compass",
            "Snorkeling Gear",
            "Dinghy",
            "Winch-Assisted Sails",
            "Air Conditioning",
            "Fully Equipped Galley",
            "Experienced Skipper",
            "Wi-Fi",
        ],
        "specs": {
            "beam_ft": 17.5,
            "draft_ft": 7.5,
            "max_speed_knots": 11,
            "cruise_speed_knots": 7,
            "engines": "1x Perkins 85 HP",
            "cabins": 3,
            "bathrooms": 3,
            "fuel_capacity_liters": 1200,
            "range_nm": 1500,
            "flag": "Croatia",
            "builder": "Camper & Nicholsons",
            "hull_material": "Mahogany on Steel Frames",
        },
        "rating": 4.6,
        "review_count": 41,
        "is_available": True,
        "is_featured": False,
    },
    {
        "name": "Pearl of the Aegean",
        "slug": "pearl-of-the-aegean",
        "type": "Explorer Yacht",
        "description": (
            "Pearl of the Aegean is a rugged yet luxurious explorer yacht designed to venture far beyond "
            "the beaten path. With a reinforced ice-class hull, long-range fuel capacity and a desalination "
            "system, she is equally at home in the Greek islands or the Norwegian fjords. Her vast main deck "
            "lounge, observation deck and well-equipped dive centre make her a favourite with adventurous charter guests."
        ),
        "capacity": 10,
        "length_ft": 135.0,
        "year_built": 2018,
        "price_per_day": 32000.00,
        "location": "Athens, Greece",
        "images": [
            "https://picsum.photos/seed/pearl-aegean-1/1200/800",
            "https://picsum.photos/seed/pearl-aegean-2/1200/800",
            "https://picsum.photos/seed/pearl-aegean-3/1200/800",
            "https://picsum.photos/seed/pearl-aegean-4/1200/800",
        ],
        "amenities": [
            "Ice-Class Hull",
            "Dive Centre",
            "Observation Deck",
            "Desalination Plant",
            "Helicopter Landing Area",
            "ROV (Remote Operated Vehicle)",
            "Expedition Tender",
            "Laboratory / Study Room",
            "Cinema",
            "Crew of 10",
            "Stabilisers",
            "Starlink Internet",
        ],
        "specs": {
            "beam_ft": 28.0,
            "draft_ft": 8.5,
            "max_speed_knots": 15,
            "cruise_speed_knots": 12,
            "engines": "2x Caterpillar 1,800 HP",
            "cabins": 5,
            "bathrooms": 6,
            "fuel_capacity_liters": 60000,
            "range_nm": 5000,
            "flag": "Marshall Islands",
            "builder": "Damen",
            "hull_material": "Steel",
        },
        "rating": 4.9,
        "review_count": 22,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Solstice",
        "slug": "solstice",
        "type": "Sailing Catamaran",
        "description": (
            "Solstice is an ultra-modern sailing catamaran equipped with fully automated sail controls and a "
            "hybrid electric propulsion system, making her one of the most eco-conscious charter yachts available. "
            "Her sweeping panoramic windows, open-plan living space and vast cockpit are ideal for those who "
            "want to sail responsibly without compromising on style or comfort. Perfect for the Maldives or the BVI."
        ),
        "capacity": 8,
        "length_ft": 70.0,
        "year_built": 2022,
        "price_per_day": 11000.00,
        "location": "Tortola, British Virgin Islands",
        "images": [
            "https://picsum.photos/seed/solstice-cat-1/1200/800",
            "https://picsum.photos/seed/solstice-cat-2/1200/800",
            "https://picsum.photos/seed/solstice-cat-3/1200/800",
            "https://picsum.photos/seed/solstice-cat-4/1200/800",
        ],
        "amenities": [
            "Hybrid Electric Propulsion",
            "Solar Array (20 kW)",
            "Automated Sail Controls",
            "E-Foil Boards",
            "Snorkeling Gear",
            "Dive Compressor",
            "Zero-Emission Tender",
            "Air Conditioning",
            "Wi-Fi via Starlink",
            "Organic Cuisine Option",
            "Crew of 2",
        ],
        "specs": {
            "beam_ft": 34.0,
            "draft_ft": 4.2,
            "max_speed_knots": 18,
            "cruise_speed_knots": 11,
            "engines": "2x Electric 60 kW + Generator",
            "cabins": 4,
            "bathrooms": 4,
            "fuel_capacity_liters": 800,
            "range_nm": 1500,
            "flag": "British Virgin Islands",
            "builder": "HH Catamarans",
            "hull_material": "Carbon Fibre Composite",
        },
        "rating": 4.9,
        "review_count": 29,
        "is_available": True,
        "is_featured": False,
    },
    {
        "name": "Maharani",
        "slug": "maharani",
        "type": "Superyacht",
        "description": (
            "Maharani is a palatial superyacht whose interior draws inspiration from the opulent palaces of "
            "Rajasthan. Hand-painted murals, inlaid marble finishes and bespoke silks adorn her seven staterooms. "
            "Yet behind this artistic grandeur lies cutting-edge stabilisation technology, hybrid propulsion and "
            "the very latest in guest entertainment systems. For those who demand the extraordinary, Maharani delivers."
        ),
        "capacity": 14,
        "length_ft": 164.0,
        "year_built": 2020,
        "price_per_day": 58000.00,
        "location": "Dubai, UAE",
        "images": [
            "https://picsum.photos/seed/maharani-1/1200/800",
            "https://picsum.photos/seed/maharani-2/1200/800",
            "https://picsum.photos/seed/maharani-3/1200/800",
            "https://picsum.photos/seed/maharani-4/1200/800",
        ],
        "amenities": [
            "Infinity Pool",
            "Helipad",
            "Spa with Hammam",
            "Private Cinema",
            "Nightclub / Beach Club",
            "Multiple Jacuzzis",
            "Crew of 14",
            "Private Chef",
            "Wine & Cigar Lounge",
            "Zero Speed Stabilisers",
            "Hybrid Propulsion",
            "Starlink",
            "Art Gallery",
        ],
        "specs": {
            "beam_ft": 32.0,
            "draft_ft": 9.5,
            "max_speed_knots": 16,
            "cruise_speed_knots": 12,
            "engines": "2x MTU 3,600 HP + Electric Drive",
            "cabins": 7,
            "bathrooms": 9,
            "fuel_capacity_liters": 78000,
            "range_nm": 4000,
            "flag": "Cayman Islands",
            "builder": "Feadship",
            "hull_material": "Steel / Aluminium",
        },
        "rating": 5.0,
        "review_count": 11,
        "is_available": True,
        "is_featured": True,
    },
    {
        "name": "Bora Breeze",
        "slug": "bora-breeze",
        "type": "Catamaran",
        "description": (
            "Named after the legendary lagoon it was designed to explore, Bora Breeze is a stunning charter "
            "catamaran with a relaxed, tropical-chic aesthetic. Her wide connecting bridge deck, retractable "
            "roof over the cockpit, and shallow draught allow access to the most pristine and secluded anchorages. "
            "Ideal for families and groups of up to 10 who want to island-hop in style and comfort."
        ),
        "capacity": 10,
        "length_ft": 58.0,
        "year_built": 2021,
        "price_per_day": 7200.00,
        "location": "Papeete, French Polynesia",
        "images": [
            "https://picsum.photos/seed/bora-breeze-1/1200/800",
            "https://picsum.photos/seed/bora-breeze-2/1200/800",
            "https://picsum.photos/seed/bora-breeze-3/1200/800",
            "https://picsum.photos/seed/bora-breeze-4/1200/800",
        ],
        "amenities": [
            "Retractable Cockpit Roof",
            "Underwater Lights",
            "Glass-Bottom Dinghy",
            "Snorkeling & Freediving Gear",
            "Paddleboards",
            "Hammock Nets",
            "BBQ",
            "Air Conditioning",
            "Wi-Fi",
            "Crew of 2",
            "Solar Panels",
            "Fishing Equipment",
        ],
        "specs": {
            "beam_ft": 28.0,
            "draft_ft": 3.8,
            "max_speed_knots": 13,
            "cruise_speed_knots": 8,
            "engines": "2x Yanmar 57 HP",
            "cabins": 4,
            "bathrooms": 4,
            "fuel_capacity_liters": 1400,
            "range_nm": 700,
            "flag": "France",
            "builder": "Lagoon",
            "hull_material": "Fibreglass",
        },
        "rating": 4.7,
        "review_count": 55,
        "is_available": True,
        "is_featured": False,
    },
    {
        "name": "Northern Star",
        "slug": "northern-star",
        "type": "Motor Yacht",
        "description": (
            "Northern Star is a distinguished displacement motor yacht renowned for her seakeeping ability "
            "and timeless design. Her classic navy-blue hull and polished stainless-steel fixtures convey a "
            "quiet authority befitting the most discerning charterers. Five staterooms accommodating ten guests "
            "are finished in finest American walnut, with custom-crafted furniture throughout. Ideal for Atlantic "
            "crossings or the coast of New England."
        ),
        "capacity": 10,
        "length_ft": 120.0,
        "year_built": 2017,
        "price_per_day": 24500.00,
        "location": "Newport, Rhode Island, USA",
        "images": [
            "https://picsum.photos/seed/northern-star-1/1200/800",
            "https://picsum.photos/seed/northern-star-2/1200/800",
            "https://picsum.photos/seed/northern-star-3/1200/800",
            "https://picsum.photos/seed/northern-star-4/1200/800",
        ],
        "amenities": [
            "Stabilisers (Underway & At Anchor)",
            "Jacuzzi",
            "Tender & Toys Garage",
            "Gym",
            "Library",
            "Formal Dining Room",
            "Crew of 8",
            "Private Chef",
            "Starlink Internet",
            "Air Conditioning",
            "Fishing Equipment",
            "Water Toys Package",
        ],
        "specs": {
            "beam_ft": 26.0,
            "draft_ft": 7.8,
            "max_speed_knots": 16,
            "cruise_speed_knots": 13,
            "engines": "2x Caterpillar 2,200 HP",
            "cabins": 5,
            "bathrooms": 6,
            "fuel_capacity_liters": 50000,
            "range_nm": 3500,
            "flag": "USA",
            "builder": "Trinity Yachts",
            "hull_material": "Steel / Aluminium",
        },
        "rating": 4.8,
        "review_count": 37,
        "is_available": True,
        "is_featured": False,
    },
    {
        "name": "Sirocco",
        "slug": "sirocco",
        "type": "Performance Sailing Yacht",
        "description": (
            "Sirocco is a thoroughbred racing-cruiser that has competed in the Sydney-Hobart and Fastnet races "
            "before being refitted to the highest charter standard. She retains every knot of her racing pedigree "
            "while offering a level of comfort that belies her competition origins. Four plush cabins, a fully "
            "equipped navigation suite and a crew of passionate sailors combine to deliver an unmatched offshore "
            "sailing adventure for up to 8 guests."
        ),
        "capacity": 8,
        "length_ft": 82.0,
        "year_built": 2016,
        "price_per_day": 9800.00,
        "location": "Sydney, Australia",
        "images": [
            "https://picsum.photos/seed/sirocco-sail-1/1200/800",
            "https://picsum.photos/seed/sirocco-sail-2/1200/800",
            "https://picsum.photos/seed/sirocco-sail-3/1200/800",
            "https://picsum.photos/seed/sirocco-sail-4/1200/800",
        ],
        "amenities": [
            "Racing Sails & Spinnakers",
            "Carbon Fibre Rigging",
            "Hydraulic Winches",
            "Navigation Suite (B&G)",
            "Dinghy",
            "Snorkeling Gear",
            "Air Conditioning",
            "Race Crew Available",
            "Wi-Fi",
            "Cockpit Cushions",
            "Full Galley",
            "Safety Equipment (EPIRB, Life Rafts)",
        ],
        "specs": {
            "beam_ft": 21.5,
            "draft_ft": 10.5,
            "max_speed_knots": 22,
            "cruise_speed_knots": 12,
            "engines": "1x Volvo Penta 200 HP",
            "cabins": 4,
            "bathrooms": 3,
            "fuel_capacity_liters": 1600,
            "range_nm": 2000,
            "flag": "Australia",
            "builder": "Cookson Boats",
            "hull_material": "Carbon Fibre / Epoxy",
        },
        "rating": 4.7,
        "review_count": 28,
        "is_available": True,
        "is_featured": False,
    },
]


async def init_db() -> None:
    logger.info("Initialising database — creating tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Tables created successfully.")

    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Yacht).limit(1))
        existing = result.scalars().first()

        if existing:
            logger.info("Database already seeded — skipping yacht seed.")
            return

        logger.info("Seeding %d sample yachts...", len(SAMPLE_YACHTS))
        for data in SAMPLE_YACHTS:
            yacht = Yacht(
                name=data["name"],
                slug=data["slug"],
                type=data["type"],
                description=data["description"],
                capacity=data["capacity"],
                length_ft=data["length_ft"],
                year_built=data["year_built"],
                price_per_day=data["price_per_day"],
                location=data["location"],
                images=data["images"],
                amenities=data["amenities"],
                specs=data["specs"],
                rating=data["rating"],
                review_count=data["review_count"],
                is_available=data["is_available"],
                is_featured=data["is_featured"],
            )
            session.add(yacht)

        await session.commit()
        logger.info("Seeding complete — %d yachts inserted.", len(SAMPLE_YACHTS))