from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlencode

from core.config import get_settings


settings = get_settings()


@dataclass
class SeedCatalogItem:
    name: str
    category: str
    brand: str
    width_cm: float
    depth_cm: float
    height_cm: float
    amazon_asin: str | None
    affiliate_url: str
    price_inr: int
    thumbnail_url: str
    glb_url: str | None
    model_status: str
    description: str
    details_json: dict[str, Any]


CATEGORY_KEYWORDS = {
    "sofa": "three seater sofa",
    "bed": "double bed frame",
    "dining_table": "dining table set",
    "wardrobe": "wardrobe 3 door",
    "chair": "accent chair",
}


MOCK_CATALOG: dict[str, list[dict[str, Any]]] = {
    "sofa": [
        {"name": "Wakefit Solace 3-Seater Sofa", "brand": "Wakefit", "dims": (210, 90, 82), "price": 28490, "material": "Fabric Upholstery"},
        {"name": "Urban Ladder Auburn Sofa", "brand": "Urban Ladder", "dims": (198, 88, 84), "price": 31999, "material": "Premium Fabric"},
        {"name": "Durian Florence Couch", "brand": "Durian", "dims": (224, 92, 81), "price": 42990, "material": "Velvet Blend"},
        {"name": "Nilkamal Palermo Sofa", "brand": "Nilkamal", "dims": (205, 86, 80), "price": 23999, "material": "Leatherette"},
        {"name": "Home Centre Milan Sofa", "brand": "Home Centre", "dims": (216, 94, 85), "price": 35999, "material": "Textured Weave"},
        {"name": "Godrej Interio Zen Sofa", "brand": "Godrej Interio", "dims": (202, 89, 79), "price": 27499, "material": "Easy-Clean Fabric"},
        {"name": "Ikea Vimle Inspired Sofa", "brand": "Nord Haven", "dims": (212, 91, 83), "price": 44999, "material": "Performance Linen"},
        {"name": "Pepperfry Oslo Sofa", "brand": "Pepperfry", "dims": (200, 87, 82), "price": 25999, "material": "Boucle Fabric"},
        {"name": "Sleepyhead Haven Sofa", "brand": "Sleepyhead", "dims": (214, 90, 84), "price": 29999, "material": "Soft-Touch Fabric"},
        {"name": "Wooden Street Aster Sofa", "brand": "Wooden Street", "dims": (208, 88, 83), "price": 33999, "material": "Chenille Blend"},
        {"name": "The Sleep Company Luxe Sofa", "brand": "The Sleep Company", "dims": (220, 93, 86), "price": 46999, "material": "SmartGRID Fabric"},
        {"name": "Furlenco Verona Sofa", "brand": "Furlenco", "dims": (206, 87, 81), "price": 27999, "material": "Woven Cotton"},
    ],
    "bed": [
        {"name": "Urban Ladder Dublin King Bed", "brand": "Urban Ladder", "dims": (200, 180, 90), "price": 38500, "material": "Sheesham Wood"},
        {"name": "Wakefit Taurus Queen Bed", "brand": "Wakefit", "dims": (206, 158, 95), "price": 21999, "material": "Engineered Wood"},
        {"name": "Pepperfry Kosmo Bed", "brand": "Pepperfry", "dims": (204, 152, 100), "price": 24999, "material": "Particle Board"},
        {"name": "Godrej Interio Mist Bed", "brand": "Godrej Interio", "dims": (211, 183, 98), "price": 42999, "material": "Solid Wood"},
        {"name": "Home Town Elara Bed", "brand": "Home Town", "dims": (208, 160, 92), "price": 26499, "material": "Oak Veneer"},
        {"name": "Sleepycat Frame Pro", "brand": "Sleepycat", "dims": (203, 153, 88), "price": 18999, "material": "Rubberwood"},
        {"name": "Furlenco Siena Bed", "brand": "Furlenco", "dims": (210, 184, 94), "price": 39999, "material": "Walnut Finish"},
        {"name": "Ikea Malm Style Bed", "brand": "Nord Haven", "dims": (207, 159, 90), "price": 22999, "material": "Ash Laminate"},
        {"name": "Durian Savoy Bed", "brand": "Durian", "dims": (214, 186, 102), "price": 48999, "material": "Premium Walnut"},
        {"name": "Wooden Street Adolph Bed", "brand": "Wooden Street", "dims": (205, 155, 96), "price": 28999, "material": "Mango Wood"},
        {"name": "Nilkamal Nordic Bed", "brand": "Nilkamal", "dims": (202, 152, 89), "price": 17499, "material": "Engineered Wood"},
        {"name": "Duroflex Elevate Bed", "brand": "Duroflex", "dims": (209, 183, 97), "price": 37999, "material": "Upholstered Frame"},
    ],
    "dining_table": [
        {"name": "Durian Lisbon 6-Seater", "brand": "Durian", "dims": (180, 90, 76), "price": 42000, "material": "Solid Wood"},
        {"name": "Urban Ladder Mercer Dining Set", "brand": "Urban Ladder", "dims": (165, 90, 76), "price": 35999, "material": "Sheesham Wood"},
        {"name": "Home Centre Hudson Dining Table", "brand": "Home Centre", "dims": (152, 90, 75), "price": 27999, "material": "Engineered Wood"},
        {"name": "Ikea Jokkmokk Inspired Set", "brand": "Nord Haven", "dims": (118, 74, 74), "price": 18999, "material": "Pine Finish"},
        {"name": "Wakefit Ashton Table", "brand": "Wakefit", "dims": (140, 85, 76), "price": 15999, "material": "Walnut Laminate"},
        {"name": "Pepperfry Capri Dining Set", "brand": "Pepperfry", "dims": (175, 90, 76), "price": 32999, "material": "Teak Finish"},
        {"name": "Wooden Street Truman Set", "brand": "Wooden Street", "dims": (160, 85, 76), "price": 30999, "material": "Sheesham"},
        {"name": "Godrej Interio Arc Table", "brand": "Godrej Interio", "dims": (180, 90, 75), "price": 44999, "material": "Tempered Glass + Wood"},
        {"name": "Nilkamal Maple Dining Set", "brand": "Nilkamal", "dims": (135, 80, 75), "price": 14999, "material": "Metal + MDF"},
        {"name": "Furlenco Verona Dining Table", "brand": "Furlenco", "dims": (150, 90, 76), "price": 26999, "material": "Natural Oak"},
        {"name": "Home Town Oslo Table", "brand": "Home Town", "dims": (170, 88, 76), "price": 24999, "material": "Acacia Finish"},
        {"name": "Sleepyhead Commune Table", "brand": "Sleepyhead", "dims": (145, 85, 75), "price": 21999, "material": "Ash Veneer"},
    ],
    "wardrobe": [
        {"name": "Godrej Interio Slimline 3-Door", "brand": "Godrej Interio", "dims": (150, 52, 190), "price": 22990, "material": "Engineered Wood"},
        {"name": "Home Centre Miller Wardrobe", "brand": "Home Centre", "dims": (120, 55, 200), "price": 18999, "material": "Laminated Board"},
        {"name": "Urban Ladder Evora Wardrobe", "brand": "Urban Ladder", "dims": (160, 58, 198), "price": 42999, "material": "Solid Wood"},
        {"name": "Pepperfry Kosmo 4-Door Wardrobe", "brand": "Pepperfry", "dims": (180, 60, 205), "price": 31999, "material": "Particle Board"},
        {"name": "Wakefit Nova Wardrobe", "brand": "Wakefit", "dims": (140, 52, 195), "price": 16999, "material": "Matte Laminate"},
        {"name": "Nilkamal Neo Wardrobe", "brand": "Nilkamal", "dims": (120, 50, 185), "price": 12499, "material": "Engineered Wood"},
        {"name": "Ikea Pax Style Wardrobe", "brand": "Nord Haven", "dims": (150, 58, 201), "price": 33999, "material": "White Oak Finish"},
        {"name": "Wooden Street Casper Wardrobe", "brand": "Wooden Street", "dims": (155, 56, 200), "price": 37999, "material": "Sheesham Wood"},
        {"name": "Durian Elle Wardrobe", "brand": "Durian", "dims": (135, 55, 198), "price": 28999, "material": "Walnut Veneer"},
        {"name": "Furlenco Sora Wardrobe", "brand": "Furlenco", "dims": (145, 57, 196), "price": 25999, "material": "Engineered Board"},
        {"name": "Duroflex Loft Wardrobe", "brand": "Duroflex", "dims": (130, 54, 191), "price": 20999, "material": "Oak Laminate"},
        {"name": "Home Town Valencia Wardrobe", "brand": "Home Town", "dims": (160, 59, 202), "price": 29999, "material": "Dark Walnut"},
    ],
    "chair": [
        {"name": "Nilkamal Floyd Lounge Chair", "brand": "Nilkamal", "dims": (76, 74, 88), "price": 12499, "material": "Leatherette"},
        {"name": "Urban Ladder Haruka Accent Chair", "brand": "Urban Ladder", "dims": (72, 78, 90), "price": 18999, "material": "Velvet Blend"},
        {"name": "Home Centre Arlo Chair", "brand": "Home Centre", "dims": (68, 72, 84), "price": 10999, "material": "Boucle Fabric"},
        {"name": "Pepperfry Oslo Accent Chair", "brand": "Pepperfry", "dims": (70, 76, 92), "price": 9999, "material": "Cotton Weave"},
        {"name": "Wakefit Cove Chair", "brand": "Wakefit", "dims": (74, 75, 87), "price": 8999, "material": "Microfiber"},
        {"name": "Godrej Interio Elm Chair", "brand": "Godrej Interio", "dims": (71, 73, 89), "price": 13499, "material": "Fabric Upholstery"},
        {"name": "Furlenco Miro Chair", "brand": "Furlenco", "dims": (69, 74, 88), "price": 11999, "material": "Textured Linen"},
        {"name": "Wooden Street Bristol Chair", "brand": "Wooden Street", "dims": (72, 72, 90), "price": 14999, "material": "Sheesham + Fabric"},
        {"name": "Durian Halo Chair", "brand": "Durian", "dims": (75, 78, 91), "price": 16999, "material": "Premium Velvet"},
        {"name": "Sleepyhead Drift Chair", "brand": "Sleepyhead", "dims": (73, 76, 89), "price": 9999, "material": "Soft-Touch Fabric"},
        {"name": "Ikea Poang Style Chair", "brand": "Nord Haven", "dims": (67, 80, 96), "price": 13999, "material": "Birch Veneer"},
        {"name": "Duroflex Nook Chair", "brand": "Duroflex", "dims": (70, 71, 86), "price": 7999, "material": "Engineered Wood + Fabric"},
    ],
}


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build_amazon_search_url(name: str, partner_tag: str | None = None) -> str:
    params = {"k": name}
    if partner_tag:
        params["tag"] = partner_tag
    return f"https://www.amazon.in/s?{urlencode(params)}"


def parse_dimensions_from_features(features: list[str] | Any, category: str) -> tuple[float, float, float]:
    entries = features or []
    for feature in entries:
        match = re.search(r"(\d+\.?\d*)\s*[xX×]\s*(\d+\.?\d*)\s*[xX×]\s*(\d+\.?\d*)\s*cm", str(feature))
        if match:
            return float(match.group(1)), float(match.group(2)), float(match.group(3))

    defaults = {
        "sofa": (200.0, 85.0, 80.0),
        "bed": (190.0, 160.0, 35.0),
        "dining_table": (160.0, 90.0, 76.0),
        "wardrobe": (140.0, 55.0, 190.0),
        "chair": (72.0, 72.0, 88.0),
    }
    return defaults.get(category, (100.0, 50.0, 75.0))


class AmazonProductService:
    def __init__(self) -> None:
        self.settings = settings

    def is_live_configured(self) -> bool:
        return all(
            [
                self.settings.amazon_access_key,
                self.settings.amazon_secret_key,
                self.settings.amazon_partner_tag,
            ]
        )

    def fetch_seed_items(self, category: str, count: int) -> list[SeedCatalogItem]:
        if self.settings.mock_external_services or not self.is_live_configured():
            return self._mock_seed_items(category, count)

        # This app intentionally defaults to the mock provider because Amazon's PA API
        # is deprecated on May 15, 2026. The provider interface is kept here so a future
        # Creators API adapter can slot in without touching the API layer.
        return self._mock_seed_items(category, count)

    def _mock_seed_items(self, category: str, count: int) -> list[SeedCatalogItem]:
        catalog = MOCK_CATALOG.get(category, [])
        results: list[SeedCatalogItem] = []

        for index, item in enumerate(catalog[:count]):
            affiliate_url = build_amazon_search_url(
                item["name"],
                self.settings.amazon_partner_tag or "roomviz-21",
            )
            placeholder = (
                "https://placehold.co/900x700/201912/F5F0E8"
                f"?text={slugify(item['name']).replace('-', '+')}"
            )
            material = item["material"]
            colors = ["Sand", "Walnut", "Charcoal", "Ivory"]
            results.append(
                SeedCatalogItem(
                    name=item["name"],
                    category=category,
                    brand=item["brand"],
                    width_cm=item["dims"][0],
                    depth_cm=item["dims"][1],
                    height_cm=item["dims"][2],
                    amazon_asin=None,
                    affiliate_url=affiliate_url,
                    price_inr=item["price"],
                    thumbnail_url=placeholder,
                    glb_url=None,
                    model_status="ready",
                    description=(
                        f"{item['name']} is curated for RoomViz's preview flow, with "
                        f"{material.lower()} and dimensions suitable for Indian homes."
                    ),
                    details_json={
                        "material": material,
                        "colors_available": colors[: (index % 4) + 1],
                        "emi": max(int(item["price"] / 18), 499),
                        "features": [
                            "Sized for compact apartments",
                            "Styled to match warm neutral interiors",
                            "Prepared with AR-ready placeholder geometry",
                        ],
                    },
                )
            )
        return results


amazon_product_service = AmazonProductService()
