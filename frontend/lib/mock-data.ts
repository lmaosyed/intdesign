import type { CatalogResponse, FurnitureItem } from "@/lib/types";
import { buildAmazonSearchUrl } from "@/lib/presentation";

const now = new Date().toISOString();

type DemoSeed = {
  id: string;
  name: string;
  category: string;
  brand: string;
  width_cm: number;
  depth_cm: number;
  height_cm: number;
  price_inr: number;
  material: string;
  colors_available: string[];
  placement_count: number;
  description: string;
  features: string[];
};

function buildPlaceholder(name: string) {
  return `https://placehold.co/900x700/201912/F5F0E8?text=${encodeURIComponent(name.replaceAll(" ", "+"))}`;
}

const demoSeeds: DemoSeed[] = [
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2001",
    name: "Wakefit Solace 3-Seater Sofa",
    category: "sofa",
    brand: "Wakefit",
    width_cm: 210,
    depth_cm: 90,
    height_cm: 82,
    price_inr: 28490,
    material: "Fabric Upholstery",
    colors_available: ["Sand", "Moss", "Clay"],
    placement_count: 18,
    description: "A clean, apartment-friendly sofa chosen for the local beta browsing flow.",
    features: [
      "Balanced for compact living rooms",
      "Soft neutral upholstery",
      "Best tested with a front-facing wall placement"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2002",
    name: "Urban Ladder Auburn Sofa",
    category: "sofa",
    brand: "Urban Ladder",
    width_cm: 198,
    depth_cm: 88,
    height_cm: 84,
    price_inr: 31999,
    material: "Premium Fabric",
    colors_available: ["Pebble", "Taupe"],
    placement_count: 15,
    description: "A softer, rounded living room profile for more premium layouts.",
    features: [
      "Rounded back silhouette",
      "Premium woven texture",
      "Good candidate for AI room previews"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2003",
    name: "Pepperfry Oslo Sofa",
    category: "sofa",
    brand: "Pepperfry",
    width_cm: 200,
    depth_cm: 87,
    height_cm: 82,
    price_inr: 25999,
    material: "Boucle Fabric",
    colors_available: ["Cream", "Stone"],
    placement_count: 13,
    description: "A compact three-seater for fast fit-checks in smaller rooms.",
    features: [
      "Smaller footprint than a sectional",
      "Textured boucle surface",
      "Easy phone-first AR demo piece"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2004",
    name: "Sleepyhead Haven Sofa",
    category: "sofa",
    brand: "Sleepyhead",
    width_cm: 214,
    depth_cm: 90,
    height_cm: 84,
    price_inr: 29999,
    material: "Soft-Touch Fabric",
    colors_available: ["Fog", "Charcoal"],
    placement_count: 11,
    description: "A broad-seated sofa that reads well in both AR and image renders.",
    features: [
      "Deep lounge seat",
      "Muted neutral finish",
      "Works well in daylight-heavy rooms"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2005",
    name: "Urban Ladder Dublin King Bed",
    category: "bed",
    brand: "Urban Ladder",
    width_cm: 200,
    depth_cm: 180,
    height_cm: 90,
    price_inr: 38500,
    material: "Sheesham Wood",
    colors_available: ["Walnut"],
    placement_count: 17,
    description: "A strong king-bed anchor for master-bedroom placement tests.",
    features: [
      "Tall headboard silhouette",
      "Warm wood finish",
      "Easy to judge bedside clearance"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2006",
    name: "Wakefit Taurus Queen Bed",
    category: "bed",
    brand: "Wakefit",
    width_cm: 206,
    depth_cm: 158,
    height_cm: 95,
    price_inr: 21999,
    material: "Engineered Wood",
    colors_available: ["Columbian Walnut"],
    placement_count: 12,
    description: "A practical queen-size option for beta users testing realistic bedrooms.",
    features: [
      "Storage-friendly proportions",
      "Engineered wood build",
      "Good for room-size sanity checks"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2007",
    name: "Pepperfry Kosmo Bed",
    category: "bed",
    brand: "Pepperfry",
    width_cm: 204,
    depth_cm: 152,
    height_cm: 100,
    price_inr: 24999,
    material: "Particle Board",
    colors_available: ["Oak", "Brown"],
    placement_count: 10,
    description: "A straightforward bed frame used for smaller-room layouts in the demo catalog.",
    features: [
      "Compact queen frame",
      "Clean linear profile",
      "Useful for side-clearance tests"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2008",
    name: "Wooden Street Adolph Bed",
    category: "bed",
    brand: "Wooden Street",
    width_cm: 205,
    depth_cm: 155,
    height_cm: 96,
    price_inr: 28999,
    material: "Mango Wood",
    colors_available: ["Honey", "Teak"],
    placement_count: 9,
    description: "A warmer timber look for users who want a more classic bedroom profile.",
    features: [
      "Natural wood tone",
      "Slightly elevated frame",
      "Photogenic in the AI render fallback"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2009",
    name: "Durian Lisbon 6-Seater",
    category: "dining_table",
    brand: "Durian",
    width_cm: 180,
    depth_cm: 90,
    height_cm: 76,
    price_inr: 42000,
    material: "Solid Wood",
    colors_available: ["Walnut", "Dark Oak"],
    placement_count: 14,
    description: "A six-seater dining anchor for open-plan homes and dining nooks.",
    features: [
      "Long rectangular top",
      "Solid wood look",
      "Great for circulation testing"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2010",
    name: "Urban Ladder Mercer Dining Set",
    category: "dining_table",
    brand: "Urban Ladder",
    width_cm: 165,
    depth_cm: 90,
    height_cm: 76,
    price_inr: 35999,
    material: "Sheesham Wood",
    colors_available: ["Honey", "Walnut"],
    placement_count: 11,
    description: "A tighter six-seater footprint for smaller apartments and dining bays.",
    features: [
      "Shorter table length",
      "Warm wood grain appearance",
      "Works well in square rooms"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2011",
    name: "Home Centre Hudson Dining Table",
    category: "dining_table",
    brand: "Home Centre",
    width_cm: 152,
    depth_cm: 90,
    height_cm: 75,
    price_inr: 27999,
    material: "Engineered Wood",
    colors_available: ["Walnut", "Cocoa"],
    placement_count: 8,
    description: "A narrower dining table for tighter family homes and breakfast spaces.",
    features: [
      "Slimmer width profile",
      "Easy to pair with benches or chairs",
      "Good for walkthrough testing"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2012",
    name: "Wakefit Ashton Table",
    category: "dining_table",
    brand: "Wakefit",
    width_cm: 140,
    depth_cm: 85,
    height_cm: 76,
    price_inr: 15999,
    material: "Walnut Laminate",
    colors_available: ["Walnut"],
    placement_count: 7,
    description: "A smaller dining solution that feels right for first-time phone testing.",
    features: [
      "Compact four-seater size",
      "Simple leg geometry",
      "Fast AR calibration piece"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2013",
    name: "Godrej Interio Slimline 3-Door",
    category: "wardrobe",
    brand: "Godrej Interio",
    width_cm: 150,
    depth_cm: 52,
    height_cm: 190,
    price_inr: 22990,
    material: "Engineered Wood",
    colors_available: ["Ash", "Teak"],
    placement_count: 9,
    description: "A tall bedroom storage piece that is ideal for wall-fit validation.",
    features: [
      "Vertical storage footprint",
      "Mirror-friendly front profile",
      "Good for doorway and depth testing"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2014",
    name: "Home Centre Miller Wardrobe",
    category: "wardrobe",
    brand: "Home Centre",
    width_cm: 120,
    depth_cm: 55,
    height_cm: 200,
    price_inr: 18999,
    material: "Laminated Board",
    colors_available: ["Beige", "Oak"],
    placement_count: 6,
    description: "A tighter wardrobe option for smaller bedrooms and rented spaces.",
    features: [
      "Narrower width",
      "Tall upright silhouette",
      "Useful for compact-room checks"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2015",
    name: "Pepperfry Kosmo 4-Door Wardrobe",
    category: "wardrobe",
    brand: "Pepperfry",
    width_cm: 180,
    depth_cm: 60,
    height_cm: 205,
    price_inr: 31999,
    material: "Particle Board",
    colors_available: ["Wenge", "Teak"],
    placement_count: 5,
    description: "A broader storage unit used to test larger bedroom layouts in the beta.",
    features: [
      "Wider wall occupancy",
      "Heavier visual mass",
      "Best for spacious rooms"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2016",
    name: "Wooden Street Casper Wardrobe",
    category: "wardrobe",
    brand: "Wooden Street",
    width_cm: 155,
    depth_cm: 56,
    height_cm: 200,
    price_inr: 37999,
    material: "Sheesham Wood",
    colors_available: ["Mahogany", "Honey"],
    placement_count: 4,
    description: "A more premium wardrobe profile with a stronger wood-first character.",
    features: [
      "Sheesham-style finish",
      "Balanced mid-large dimensions",
      "Clear for wall-depth testing"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2017",
    name: "Nilkamal Floyd Lounge Chair",
    category: "chair",
    brand: "Nilkamal",
    width_cm: 76,
    depth_cm: 74,
    height_cm: 88,
    price_inr: 12499,
    material: "Leatherette",
    colors_available: ["Tan", "Graphite", "Forest"],
    placement_count: 16,
    description: "A compact accent chair that makes room-corner testing easy.",
    features: [
      "Small footprint",
      "Bold accent presence",
      "Great for single-piece AR tests"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2018",
    name: "Urban Ladder Haruka Accent Chair",
    category: "chair",
    brand: "Urban Ladder",
    width_cm: 72,
    depth_cm: 78,
    height_cm: 90,
    price_inr: 18999,
    material: "Velvet Blend",
    colors_available: ["Olive", "Rust"],
    placement_count: 12,
    description: "A fuller accent chair with a more decorative silhouette for richer renders.",
    features: [
      "Rounded arms",
      "Velvet-like softness",
      "Strong visual anchor in corners"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2019",
    name: "Home Centre Arlo Chair",
    category: "chair",
    brand: "Home Centre",
    width_cm: 68,
    depth_cm: 72,
    height_cm: 84,
    price_inr: 10999,
    material: "Boucle Fabric",
    colors_available: ["Ivory", "Pebble"],
    placement_count: 8,
    description: "A soft modern occasional chair for quick single-item testing on phone.",
    features: [
      "Lightweight appearance",
      "Rounded boucle profile",
      "Simple to preview in tight rooms"
    ]
  },
  {
    id: "0f9db23a-0011-4bc5-8a90-1b4c54be2020",
    name: "Godrej Interio Elm Chair",
    category: "chair",
    brand: "Godrej Interio",
    width_cm: 71,
    depth_cm: 73,
    height_cm: 89,
    price_inr: 13499,
    material: "Fabric Upholstery",
    colors_available: ["Mink", "Olive"],
    placement_count: 7,
    description: "A balanced lounge chair with cleaner lines for modern Indian interiors.",
    features: [
      "Supportive upright back",
      "Neutral upholstery",
      "Reliable fit check for study corners"
    ]
  }
];

export const mockFurniture: FurnitureItem[] = demoSeeds.map((item) => ({
  ...item,
  amazon_asin: null,
  affiliate_url: buildAmazonSearchUrl(item.name),
  thumbnail_url: buildPlaceholder(item.name),
  glb_url: null,
  model_status: "ready",
  details_json: {
    material: item.material,
    colors_available: item.colors_available,
    emi: Math.max(Math.round(item.price_inr / 18), 499),
    features: item.features,
  },
  created_at: now
}));

export const mockCatalogResponse: CatalogResponse = {
  items: mockFurniture,
  total: mockFurniture.length
};
