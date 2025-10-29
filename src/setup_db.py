"""
Database Setup. Run this code to create your database. 

python setup_db.py

"""
import sys
sys.path.insert(0, 'src')

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.parts import Base, Part, Pricing, PartCategory, PriceCondition # type: ignore
from app.models.build_list import Build, BuildPart
from app.models.users import User

# Create SQLite database
engine = create_engine('sqlite:///./pc_builder.db', echo=True)

# Create all tables
Base.metadata.create_all(engine)

# Create session
Session = sessionmaker(bind=engine)
session = Session()

print("✅ Database tables created!")

# To add more parts to a certain category, have to increment category name. IE: CPU1, CPU2, Motherboard1, Motherboard2

# CPUs 
# CPU1
cpu1 = Part(
    name="AMD Ryzen 7 9800X3D",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={
        "socket": "AM5",
        "tdp_watts": 120,
        "integrated_graphics": True
    }
)

cpu1_price = Pricing(
    part=cpu1,
    source="Newegg",
    condition=PriceCondition.NEW,
    price=479.00,
    url="https://www.newegg.com/amd-ryzen-7-9000-series-ryzen-7-9800x3d/p/N82E16819113877"
)

cpu2 = Part(
    name="AMD Ryzen 5 7600X",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={
        "socket": "AM5",
        "tdp_watts": 105,
        "integrated_graphics": True
    }
)

cpu2_price = Pricing(
    part=cpu2,
    source="Newegg",
    condition=PriceCondition.NEW,
    price=174.49,
    url="https://www.newegg.com/p/N82E16819113770"
)


# Motherboard
motherboard = Part(
    name="ASUS ROG Strix X870E-E Gaming WiFi",
    manufacturer="ASUS",
    category=PartCategory.MOTHERBOARD,
    specs={
        "socket": "AM5",
        "ram_type": "DDR5",
        "form_factor": "ATX",
        "ram_slots": 4
    }
)

mobo_price_new = Pricing(
    part=motherboard,
    source="Amazon",
    condition=PriceCondition.NEW,
    price=699.99
)

mobo_price_used = Pricing(
    part=motherboard,
    source="eBay",
    condition=PriceCondition.USED,
    price=549.99
)

# RAM
ram = Part(
    name="G.Skill Trident Z5 RGB 32GB DDR5-6000",
    manufacturer="G.Skill",
    category=PartCategory.RAM,
    specs={
        "type": "DDR5",
        "speed_mhz": 6000,
        "capacity_gb": 32,
        "modules": 2
    }
)

ram_price = Pricing(
    part=ram,
    source="Newegg",
    condition=PriceCondition.NEW,
    price=189.99
)

# GPU
gpu = Part(
    name="NVIDIA GeForce RTX 4070 Ti Super",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={
        "tdp_watts": 285,
        "length_mm": 304,
        "pcie_slots": 2.5
    }
)

gpu_price_new = Pricing(
    part=gpu,
    source="Best Buy",
    condition=PriceCondition.NEW,
    price=799.99
)

gpu_price_used = Pricing(
    part=gpu,
    source="eBay",
    condition=PriceCondition.USED,
    price=650.00
)

# PSU
psu = Part(
    name="Corsair RM850x 850W 80+ Gold",
    manufacturer="Corsair",
    category=PartCategory.PSU,
    specs={
        "wattage": 850,
        "efficiency_rating": "80+ Gold",
        "modular": True
    }
)

psu_price = Pricing(
    part=psu,
    source="Amazon",
    condition=PriceCondition.NEW,
    price=129.99
)

# Storage
storage = Part(
    name="Samsung 990 Pro 2TB NVMe SSD",
    manufacturer="Samsung",
    category=PartCategory.STORAGE,
    specs={
        "capacity_gb": 2000,
        "type": "NVMe",
        "form_factor": "M.2 2280"
    }
)

storage_price = Pricing(
    part=storage,
    source="Amazon",
    condition=PriceCondition.NEW,
    price=159.99
)

# Case
case = Part(
    name="Fractal Design Torrent Compact",
    manufacturer="Fractal Design",
    category=PartCategory.CASE,
    specs={
        "form_factor": "ATX",
        "max_gpu_length_mm": 355
    }
)

case_price = Pricing(
    part=case,
    source="Newegg",
    condition=PriceCondition.NEW,
    price=149.99
)

# Add everything to database
session.add_all([cpu1, cpu2, motherboard, ram, gpu, psu, storage, case])
session.add_all([cpu1_price, cpu2_price, mobo_price_new, mobo_price_used, ram_price, gpu_price_new, gpu_price_used, psu_price, storage_price, case_price])

session.commit()

print("\n✅ Successfully added parts to database!")

session.close()
print("\n✅ Setup complete! Database ready to use.")