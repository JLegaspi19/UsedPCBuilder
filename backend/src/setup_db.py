"""
Database Setup. Run this code to create your database. 

python setup_db.py
"""

import sys
sys.path.insert(0, "src")

from sqlalchemy.orm import sessionmaker

from app.core.database import Base, engine  

from app.models.user import User
from app.models.parts import Part, Pricing, PartCategory, PriceCondition  
from app.models.build_list import Build, BuildPart

# Create all tables
Base.metadata.create_all(bind=engine)

# Create session
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

print("\nDatabase tables created!")

# ===== CPUs =====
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
cpu1_price = Pricing(part=cpu1, source="Newegg", condition=PriceCondition.NEW, price=479.00, url="https://www.newegg.com/amd-ryzen-7-9000-series-ryzen-7-9800x3d/p/N82E16819113877")

# CPU2
cpu2 = Part(
    name="AMD Ryzen 5 7600X",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={"socket": "AM5", "tdp_watts": 105, "integrated_graphics": True}
)
cpu2_price = Pricing(part=cpu2, source="Newegg", condition=PriceCondition.NEW, price=174.49, url="https://www.newegg.com/p/N82E16819113770")

# CPU3
cpu3 = Part(
    name="Intel Core i9-14900K",
    manufacturer="Intel",
    category=PartCategory.CPU,
    specs={"socket": "LGA1700", "tdp_watts": 125, "integrated_graphics": True}
)
cpu3_price_new = Pricing(part=cpu3, source="Amazon", condition=PriceCondition.NEW, price=589.99, url="https://www.amazon.com/Intel-i9-14900K-Desktop-Processor-P-cores/dp/B0CGJ4MLD7")
cpu3_price_used = Pricing(part=cpu3, source="eBay", condition=PriceCondition.USED, price=449.99, url="https://www.ebay.com/sch/i.html?_nkw=intel+i9-14900k")

# CPU4
cpu4 = Part(
    name="Intel Core i7-14700K",
    manufacturer="Intel",
    category=PartCategory.CPU,
    specs={"socket": "LGA1700", "tdp_watts": 125, "integrated_graphics": True}
)
cpu4_price = Pricing(part=cpu4, source="Newegg", condition=PriceCondition.NEW, price=409.99, url="https://www.newegg.com/intel-core-i7-14700k/p/N82E16819118445")

# CPU5
cpu5 = Part(
    name="AMD Ryzen 9 7950X",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={"socket": "AM5", "tdp_watts": 170, "integrated_graphics": True}
)
cpu5_price = Pricing(part=cpu5, source="Amazon", condition=PriceCondition.NEW, price=549.99, url="https://www.amazon.com/AMD-Ryzen-7950X-32-Thread-Processor/dp/B0BBHD5D8Y")

# CPU6
cpu6 = Part(
    name="Intel Core i5-14600K",
    manufacturer="Intel",
    category=PartCategory.CPU,
    specs={"socket": "LGA1700", "tdp_watts": 125, "integrated_graphics": True}
)
cpu6_price_new = Pricing(part=cpu6, source="Best Buy", condition=PriceCondition.NEW, price=319.99, url="https://www.bestbuy.com/site/intel-core-i5-14600k/6561612.p")
cpu6_price_used = Pricing(part=cpu6, source="eBay", condition=PriceCondition.USED, price=249.99, url="https://www.ebay.com/sch/i.html?_nkw=intel+i5-14600k")

# CPU7
cpu7 = Part(
    name="AMD Ryzen 5 5600X",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={"socket": "AM4", "tdp_watts": 65, "integrated_graphics": False}
)
cpu7_price_new = Pricing(part=cpu7, source="Amazon", condition=PriceCondition.NEW, price=149.99, url="https://www.amazon.com/AMD-Ryzen-5600X-12-Thread-Processor/dp/B08166SLDF")
cpu7_price_used = Pricing(part=cpu7, source="eBay", condition=PriceCondition.USED, price=89.99, url="https://www.ebay.com/sch/i.html?_nkw=amd+ryzen+5+5600x")

# CPU8
cpu8 = Part(
    name="Intel Core i3-14100",
    manufacturer="Intel",
    category=PartCategory.CPU,
    specs={"socket": "LGA1700", "tdp_watts": 60, "integrated_graphics": True}
)
cpu8_price = Pricing(part=cpu8, source="Newegg", condition=PriceCondition.NEW, price=139.99, url="https://www.newegg.com/intel-core-i3-14100/p/N82E16819118443")

# CPU9
cpu9 = Part(
    name="AMD Ryzen 7 5800X3D",
    manufacturer="AMD",
    category=PartCategory.CPU,
    specs={"socket": "AM4", "tdp_watts": 105, "integrated_graphics": False}
)
cpu9_price_new = Pricing(part=cpu9, source="Amazon", condition=PriceCondition.NEW, price=299.99, url="https://www.amazon.com/AMD-Ryzen-5800X3D-16-Thread-Processor/dp/B09VCNP7M1")
cpu9_price_used = Pricing(part=cpu9, source="eBay", condition=PriceCondition.USED, price=229.99, url="https://www.ebay.com/sch/i.html?_nkw=amd+ryzen+7+5800x3d")

# CPU10
cpu10 = Part(
    name="Intel Core i5-12400F",
    manufacturer="Intel",
    category=PartCategory.CPU,
    specs={"socket": "LGA1700", "tdp_watts": 65, "integrated_graphics": False}
)
cpu10_price_new = Pricing(part=cpu10, source="Newegg", condition=PriceCondition.NEW, price=149.99, url="https://www.newegg.com/intel-core-i5-12400f/p/N82E16819118360")
cpu10_price_used = Pricing(part=cpu10, source="eBay", condition=PriceCondition.USED, price=99.99, url="https://www.ebay.com/sch/i.html?_nkw=intel+i5-12400f")

# ===== MOTHERBOARDS =====
# Motherboard1
motherboard1 = Part(
    name="ASUS ROG Strix X870E-E Gaming WiFi",
    manufacturer="ASUS",
    category=PartCategory.MOTHERBOARD,
    specs={"socket": "AM5", "ram_type": "DDR5", "form_factor": "ATX", "ram_slots": 4}
)
mobo1_price_new = Pricing(part=motherboard1, source="Amazon", condition=PriceCondition.NEW, price=699.99, url="https://www.amazon.com/ASUS-X870E-E-Motherboard-PCIe-Socket/dp/B0DGQ7ZR8B")
mobo1_price_used = Pricing(part=motherboard1, source="eBay", condition=PriceCondition.USED, price=549.99, url="https://www.ebay.com/sch/i.html?_nkw=asus+rog+strix+x870e")

# Motherboard2
motherboard2 = Part(
    name="MSI MAG B650 TOMAHAWK WIFI",
    manufacturer="MSI",
    category=PartCategory.MOTHERBOARD,
    specs={"socket": "AM5", "ram_type": "DDR5", "form_factor": "ATX", "ram_slots": 4}
)
mobo2_price = Pricing(part=motherboard2, source="Newegg", condition=PriceCondition.NEW, price=199.99, url="https://www.newegg.com/msi-mag-b650-tomahawk-wifi/p/N82E16813144583")

# Motherboard3
motherboard3 = Part(
    name="ASUS TUF Gaming Z790-Plus WiFi",
    manufacturer="ASUS",
    category=PartCategory.MOTHERBOARD,
    specs={"socket": "LGA1700", "ram_type": "DDR5", "form_factor": "ATX", "ram_slots": 4}
)
mobo3_price_new = Pricing(part=motherboard3, source="Amazon", condition=PriceCondition.NEW, price=299.99, url="https://www.amazon.com/ASUS-TUF-Z790-PLUS-Motherboard-Thunderbolt/dp/B0BG6M5TQN")
mobo3_price_used = Pricing(part=motherboard3, source="eBay", condition=PriceCondition.USED, price=219.99, url="https://www.ebay.com/sch/i.html?_nkw=asus+tuf+z790+plus")

# Motherboard4
motherboard4 = Part(
    name="Gigabyte B760M DS3H",
    manufacturer="Gigabyte",
    category=PartCategory.MOTHERBOARD,
    specs={"socket": "LGA1700", "ram_type": "DDR4", "form_factor": "Micro ATX", "ram_slots": 4}
)
mobo4_price = Pricing(part=motherboard4, source="Newegg", condition=PriceCondition.NEW, price=119.99, url="https://www.newegg.com/gigabyte-b760m-ds3h/p/N82E16813145413")

# Motherboard5
motherboard5 = Part(
    name="ASRock B550M Steel Legend",
    manufacturer="ASRock",
    category=PartCategory.MOTHERBOARD,
    specs={"socket": "AM4", "ram_type": "DDR4", "form_factor": "Micro ATX", "ram_slots": 4}
)
mobo5_price_new = Pricing(part=motherboard5, source="Amazon", condition=PriceCondition.NEW, price=129.99, url="https://www.amazon.com/ASRock-B550M-Supports-Processors-Motherboard/dp/B089VYF5VF")
mobo5_price_used = Pricing(part=motherboard5, source="eBay", condition=PriceCondition.USED, price=79.99, url="https://www.ebay.com/sch/i.html?_nkw=asrock+b550m+steel+legend")

# ===== RAM =====
# RAM1
ram1 = Part(
    name="G.Skill Trident Z5 RGB 32GB DDR5-6000",
    manufacturer="G.Skill",
    category=PartCategory.RAM,
    specs={"type": "DDR5", "speed_mhz": 6000, "capacity_gb": 32, "modules": 2}
)
ram1_price = Pricing(part=ram1, source="Newegg", condition=PriceCondition.NEW, price=189.99, url="https://www.newegg.com/g-skill-32gb-288-pin-ddr5-sdram/p/N82E16820374509")

# RAM2
ram2 = Part(
    name="Corsair Vengeance RGB 32GB DDR5-5600",
    manufacturer="Corsair",
    category=PartCategory.RAM,
    specs={"type": "DDR5", "speed_mhz": 5600, "capacity_gb": 32, "modules": 2}
)
ram2_price = Pricing(part=ram2, source="Amazon", condition=PriceCondition.NEW, price=149.99, url="https://www.amazon.com/Corsair-Vengeance-5600MHz-Computer-Memory/dp/B0BRDX2X54")

# RAM3
ram3 = Part(
    name="Kingston Fury Beast 16GB DDR5-5200",
    manufacturer="Kingston",
    category=PartCategory.RAM,
    specs={"type": "DDR5", "speed_mhz": 5200, "capacity_gb": 16, "modules": 2}
)
ram3_price = Pricing(part=ram3, source="Best Buy", condition=PriceCondition.NEW, price=79.99, url="https://www.bestbuy.com/site/kingston-fury-beast-16gb-ddr5/6509732.p")

# RAM4
ram4 = Part(
    name="Corsair Vengeance LPX 32GB DDR4-3600",
    manufacturer="Corsair",
    category=PartCategory.RAM,
    specs={"type": "DDR4", "speed_mhz": 3600, "capacity_gb": 32, "modules": 2}
)
ram4_price_new = Pricing(part=ram4, source="Amazon", condition=PriceCondition.NEW, price=89.99, url="https://www.amazon.com/Corsair-Vengeance-3600MHz-Desktop-Memory/dp/B07RM39V5F")
ram4_price_used = Pricing(part=ram4, source="eBay", condition=PriceCondition.USED, price=59.99, url="https://www.ebay.com/sch/i.html?_nkw=corsair+vengeance+lpx+32gb+3600")

# RAM5
ram5 = Part(
    name="G.Skill Ripjaws V 16GB DDR4-3200",
    manufacturer="G.Skill",
    category=PartCategory.RAM,
    specs={"type": "DDR4", "speed_mhz": 3200, "capacity_gb": 16, "modules": 2}
)
ram5_price_new = Pricing(part=ram5, source="Newegg", condition=PriceCondition.NEW, price=49.99, url="https://www.newegg.com/g-skill-16gb-288-pin-ddr4-sdram/p/N82E16820232090")
ram5_price_used = Pricing(part=ram5, source="eBay", condition=PriceCondition.USED, price=29.99, url="https://www.ebay.com/sch/i.html?_nkw=g.skill+ripjaws+v+16gb+3200")

# RAM6
ram6 = Part(
    name="TeamGroup T-Force Delta RGB 32GB DDR4-3200",
    manufacturer="TeamGroup",
    category=PartCategory.RAM,
    specs={"type": "DDR4", "speed_mhz": 3200, "capacity_gb": 32, "modules": 2}
)
ram6_price = Pricing(part=ram6, source="Amazon", condition=PriceCondition.NEW, price=74.99, url="https://www.amazon.com/TEAMGROUP-T-Force-3200MHz-Desktop-TF3D432G3200HC16CDC01/dp/B07T62Y4YN")

# ===== GPUs =====
# GPU1
gpu1 = Part(
    name="NVIDIA GeForce RTX 4070 Ti Super",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={"tdp_watts": 285, "length_mm": 304, "pcie_slots": 2.5}
)
gpu1_price_new = Pricing(part=gpu1, source="Best Buy", condition=PriceCondition.NEW, price=799.99, url="https://www.bestbuy.com/site/nvidia-geforce-rtx-4070-ti-super/6571494.p")
gpu1_price_used = Pricing(part=gpu1, source="eBay", condition=PriceCondition.USED, price=650.00, url="https://www.ebay.com/sch/i.html?_nkw=rtx+4070+ti+super")

# GPU2
gpu2 = Part(
    name="AMD Radeon RX 7900 XTX",
    manufacturer="AMD",
    category=PartCategory.GPU,
    specs={"tdp_watts": 355, "length_mm": 320, "pcie_slots": 3}
)
gpu2_price_new = Pricing(part=gpu2, source="Amazon", condition=PriceCondition.NEW, price=899.99, url="https://www.amazon.com/XFX-Speedster-MERC310-Graphics-RX-79XMERCB9/dp/B0BQHX87JK")
gpu2_price_used = Pricing(part=gpu2, source="eBay", condition=PriceCondition.USED, price=749.99, url="https://www.ebay.com/sch/i.html?_nkw=amd+rx+7900+xtx")

# GPU3
gpu3 = Part(
    name="NVIDIA GeForce RTX 4060 Ti",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={"tdp_watts": 160, "length_mm": 244, "pcie_slots": 2}
)
gpu3_price = Pricing(part=gpu3, source="Newegg", condition=PriceCondition.NEW, price=399.99, url="https://www.newegg.com/msi-geforce-rtx-4060-ti-rtx-4060-ti-gaming-x-8g/p/N82E16814137766")

# GPU4
gpu4 = Part(
    name="AMD Radeon RX 7600",
    manufacturer="AMD",
    category=PartCategory.GPU,
    specs={"tdp_watts": 165, "length_mm": 204, "pcie_slots": 2}
)
gpu4_price_new = Pricing(part=gpu4, source="Amazon", condition=PriceCondition.NEW, price=269.99, url="https://www.amazon.com/XFX-Speedster-SWFT210-Graphics-RX-76PSWFT9/dp/B0C49V6V4S")
gpu4_price_used = Pricing(part=gpu4, source="eBay", condition=PriceCondition.USED, price=199.99, url="https://www.ebay.com/sch/i.html?_nkw=amd+rx+7600")

# GPU5
gpu5 = Part(
    name="NVIDIA GeForce RTX 3070",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={"tdp_watts": 220, "length_mm": 267, "pcie_slots": 2}
)
gpu5_price_new = Pricing(part=gpu5, source="Best Buy", condition=PriceCondition.NEW, price=499.99, url="https://www.bestbuy.com/site/nvidia-geforce-rtx-3070/6429442.p")
gpu5_price_used = Pricing(part=gpu5, source="eBay", condition=PriceCondition.USED, price=329.99, url="https://www.ebay.com/sch/i.html?_nkw=rtx+3070")

# GPU6
gpu6 = Part(
    name="AMD Radeon RX 6700 XT",
    manufacturer="AMD",
    category=PartCategory.GPU,
    specs={"tdp_watts": 230, "length_mm": 267, "pcie_slots": 2.5}
)
gpu6_price_used = Pricing(part=gpu6, source="eBay", condition=PriceCondition.USED, price=249.99, url="https://www.ebay.com/sch/i.html?_nkw=amd+rx+6700+xt")

# GPU7
gpu7 = Part(
    name="NVIDIA GeForce RTX 3060",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={"tdp_watts": 170, "length_mm": 242, "pcie_slots": 2}
)
gpu7_price_new = Pricing(part=gpu7, source="Amazon", condition=PriceCondition.NEW, price=329.99, url="https://www.amazon.com/ASUS-Graphics-DisplayPort-Axial-tech-2-7-Slot/dp/B08W8DGK3X")
gpu7_price_used = Pricing(part=gpu7, source="eBay", condition=PriceCondition.USED, price=219.99, url="https://www.ebay.com/sch/i.html?_nkw=rtx+3060")

# GPU8
gpu8 = Part(
    name="NVIDIA GeForce GTX 1660 Super",
    manufacturer="NVIDIA",
    category=PartCategory.GPU,
    specs={"tdp_watts": 125, "length_mm": 229, "pcie_slots": 2}
)
gpu8_price_used = Pricing(part=gpu8, source="eBay", condition=PriceCondition.USED, price=139.99, url="https://www.ebay.com/sch/i.html?_nkw=gtx+1660+super")

# ===== PSUs =====
# PSU1
psu1 = Part(
    name="Corsair RM850x 850W 80+ Gold",
    manufacturer="Corsair",
    category=PartCategory.PSU,
    specs={"wattage": 850, "efficiency_rating": "80+ Gold", "modular": True}
)
psu1_price = Pricing(part=psu1, source="Amazon", condition=PriceCondition.NEW, price=129.99, url="https://www.amazon.com/CORSAIR-RM850x-Certified-Modular-Supply/dp/B07XGLQX7D")

# PSU2
psu2 = Part(
    name="EVGA SuperNOVA 750 G6 750W 80+ Gold",
    manufacturer="EVGA",
    category=PartCategory.PSU,
    specs={"wattage": 750, "efficiency_rating": "80+ Gold", "modular": True}
)
psu2_price = Pricing(part=psu2, source="Newegg", condition=PriceCondition.NEW, price=109.99, url="https://www.newegg.com/evga-supernova-750-g6-220-g6-0750-x1-750w/p/N82E16817438200")

# PSU3
psu3 = Part(
    name="Corsair RM1000x 1000W 80+ Gold",
    manufacturer="Corsair",
    category=PartCategory.PSU,
    specs={"wattage": 1000, "efficiency_rating": "80+ Gold", "modular": True}
)
psu3_price = Pricing(part=psu3, source="Amazon", condition=PriceCondition.NEW, price=179.99, url="https://www.amazon.com/CORSAIR-RM1000x-Certified-Modular-Supply/dp/B07XGLQX8C")

# PSU4
psu4 = Part(
    name="Thermaltake Toughpower GF1 650W 80+ Gold",
    manufacturer="Thermaltake",
    category=PartCategory.PSU,
    specs={"wattage": 650, "efficiency_rating": "80+ Gold", "modular": True}
)
psu4_price_new = Pricing(part=psu4, source="Newegg", condition=PriceCondition.NEW, price=89.99, url="https://www.newegg.com/thermaltake-toughpower-gf1-ps-tpd-0650fnfagu-1-650w/p/N82E16817153398")
psu4_price_used = Pricing(part=psu4, source="eBay", condition=PriceCondition.USED, price=59.99, url="https://www.ebay.com/sch/i.html?_nkw=thermaltake+toughpower+gf1+650w")

# PSU5
psu5 = Part(
    name="Seasonic Focus GX-550 550W 80+ Gold",
    manufacturer="Seasonic",
    category=PartCategory.PSU,
    specs={"wattage": 550, "efficiency_rating": "80+ Gold", "modular": True}
)
psu5_price = Pricing(part=psu5, source="Amazon", condition=PriceCondition.NEW, price=79.99, url="https://www.amazon.com/Seasonic-SSR-550FX-Modular-Warranty-System/dp/B07WVMDZMZ")

# ===== STORAGE =====
# Storage1
storage1 = Part(
    name="Samsung 990 Pro 2TB NVMe SSD",
    manufacturer="Samsung",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 2000, "type": "NVMe", "form_factor": "M.2 2280"}
)
storage1_price = Pricing(part=storage1, source="Amazon", condition=PriceCondition.NEW, price=159.99, url="https://www.amazon.com/SAMSUNG-Internal-Expansion-MZ-V9P2T0B-AM/dp/B0BHJJ9Y77")

# Storage2
storage2 = Part(
    name="WD Black SN850X 1TB NVMe SSD",
    manufacturer="Western Digital",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 1000, "type": "NVMe", "form_factor": "M.2 2280"}
)
storage2_price = Pricing(part=storage2, source="Newegg", condition=PriceCondition.NEW, price=99.99, url="https://www.newegg.com/western-digital-1tb-black-sn850x-nvme/p/N82E16820250248")

# Storage3
storage3 = Part(
    name="Crucial P3 Plus 4TB NVMe SSD",
    manufacturer="Crucial",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 4000, "type": "NVMe", "form_factor": "M.2 2280"}
)
storage3_price = Pricing(part=storage3, source="Amazon", condition=PriceCondition.NEW, price=269.99, url="https://www.amazon.com/Crucial-Plus-PCIe-NAND-5000MB/dp/B0B25LQQPC")

# Storage4
storage4 = Part(
    name="Samsung 870 EVO 1TB SATA SSD",
    manufacturer="Samsung",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 1000, "type": "SATA", "form_factor": "2.5 inch"}
)
storage4_price_new = Pricing(part=storage4, source="Best Buy", condition=PriceCondition.NEW, price=99.99, url="https://www.bestbuy.com/site/samsung-870-evo-1tb-sata-ssd/6445680.p")
storage4_price_used = Pricing(part=storage4, source="eBay", condition=PriceCondition.USED, price=69.99, url="https://www.ebay.com/sch/i.html?_nkw=samsung+870+evo+1tb")

# Storage5
storage5 = Part(
    name="Kingston NV2 500GB NVMe SSD",
    manufacturer="Kingston",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 500, "type": "NVMe", "form_factor": "M.2 2280"}
)
storage5_price = Pricing(part=storage5, source="Amazon", condition=PriceCondition.NEW, price=39.99, url="https://www.amazon.com/Kingston-500GB-Internal-Solid-SNV2S/dp/B0BBY8XBKV")

# Storage6
storage6 = Part(
    name="Seagate Barracuda 2TB HDD",
    manufacturer="Seagate",
    category=PartCategory.STORAGE,
    specs={"capacity_gb": 2000, "type": "HDD", "form_factor": "3.5 inch"}
)
storage6_price = Pricing(part=storage6, source="Newegg", condition=PriceCondition.NEW, price=54.99, url="https://www.newegg.com/seagate-barracuda-st2000dm008-2tb/p/N82E16822184773")

# ===== CASES =====
# Case1
case1 = Part(
    name="Fractal Design Torrent Compact",
    manufacturer="Fractal Design",
    category=PartCategory.CASE,
    specs={"form_factor": "ATX", "max_gpu_length_mm": 355}
)
case1_price = Pricing(part=case1, source="Newegg", condition=PriceCondition.NEW, price=149.99, url="https://www.newegg.com/black-fractal-design-torrent-compact-atx-mid-tower/p/N82E16811352150")

# Case2
case2 = Part(
    name="NZXT H510 Flow",
    manufacturer="NZXT",
    category=PartCategory.CASE,
    specs={"form_factor": "ATX", "max_gpu_length_mm": 381}
)
case2_price = Pricing(part=case2, source="Amazon", condition=PriceCondition.NEW, price=89.99, url="https://www.amazon.com/NZXT-H510-Flow-CA-H52FB-01-Dual-Tempered/dp/B097BYN1B9")

# Case3
case3 = Part(
    name="Corsair 4000D Airflow",
    manufacturer="Corsair",
    category=PartCategory.CASE,
    specs={"form_factor": "ATX", "max_gpu_length_mm": 360}
)
case3_price = Pricing(part=case3, source="Best Buy", condition=PriceCondition.NEW, price=104.99, url="https://www.bestbuy.com/site/corsair-4000d-airflow-atx-mid-tower/6424146.p")

# Case4
case4 = Part(
    name="Lian Li O11 Dynamic EVO",
    manufacturer="Lian Li",
    category=PartCategory.CASE,
    specs={"form_factor": "ATX", "max_gpu_length_mm": 420}
)
case4_price = Pricing(part=case4, source="Newegg", condition=PriceCondition.NEW, price=169.99, url="https://www.newegg.com/black-lian-li-o11-dynamic-evo-atx-mid-tower/p/N82E16811112647")

# Case5
case5 = Part(
    name="Cooler Master MasterBox Q300L",
    manufacturer="Cooler Master",
    category=PartCategory.CASE,
    specs={"form_factor": "Micro ATX", "max_gpu_length_mm": 360}
)
case5_price_new = Pricing(part=case5, source="Amazon", condition=PriceCondition.NEW, price=49.99, url="https://www.amazon.com/Cooler-Master-MasterBox-Q300L-Micro-ATX/dp/B0785GRMPG")
case5_price_used = Pricing(part=case5, source="eBay", condition=PriceCondition.USED, price=29.99, url="https://www.ebay.com/sch/i.html?_nkw=cooler+master+q300l")

# Add all parts to database
all_parts = [
    cpu1, cpu2, cpu3, cpu4, cpu5, cpu6, cpu7, cpu8, cpu9, cpu10,
    motherboard1, motherboard2, motherboard3, motherboard4, motherboard5,
    ram1, ram2, ram3, ram4, ram5, ram6,
    gpu1, gpu2, gpu3, gpu4, gpu5, gpu6, gpu7, gpu8,
    psu1, psu2, psu3, psu4, psu5,
    storage1, storage2, storage3, storage4, storage5, storage6,
    case1, case2, case3, case4, case5
]

all_prices = [
    cpu1_price, cpu2_price, cpu3_price_new, cpu3_price_used, cpu4_price, cpu5_price, 
    cpu6_price_new, cpu6_price_used, cpu7_price_new, cpu7_price_used, cpu8_price, 
    cpu9_price_new, cpu9_price_used, cpu10_price_new, cpu10_price_used,
    mobo1_price_new, mobo1_price_used, mobo2_price, mobo3_price_new, mobo3_price_used, 
    mobo4_price, mobo5_price_new, mobo5_price_used,
    ram1_price, ram2_price, ram3_price, ram4_price_new, ram4_price_used, 
    ram5_price_new, ram5_price_used, ram6_price,
    gpu1_price_new, gpu1_price_used, gpu2_price_new, gpu2_price_used, gpu3_price, 
    gpu4_price_new, gpu4_price_used, gpu5_price_new, gpu5_price_used, 
    gpu6_price_used, gpu7_price_new, gpu7_price_used, gpu8_price_used,
    psu1_price, psu2_price, psu3_price, psu4_price_new, psu4_price_used, psu5_price,
    storage1_price, storage2_price, storage3_price, storage4_price_new, storage4_price_used, 
    storage5_price, storage6_price,
    case1_price, case2_price, case3_price, case4_price, case5_price_new, case5_price_used
]

session.add_all(all_parts)
session.add_all(all_prices)

session.commit()

print(f"\nSuccessfully added {len(all_parts)} parts to database!")
print(f"Successfully added {len(all_prices)} price listings to database!")

session.close()
print("\nSetup complete! Database ready to use.\n")