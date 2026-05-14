import type { FurnitureItem } from "@/lib/types";

const categoryLabels: Record<string, string> = {
  sofa: "Sofa",
  bed: "Bed",
  dining_table: "Dining Table",
  wardrobe: "Wardrobe",
  chair: "Chair"
};

const categoryModels: Record<string, string> = {
  sofa: "/models/sofa.glb",
  bed: "/models/bed.glb",
  dining_table: "/models/dining_table.glb",
  wardrobe: "/models/wardrobe.glb",
  chair: "/models/chair.glb"
};

function createSilhouette(category: string) {
  if (category === "sofa") {
    return `
      <rect x="160" y="236" width="360" height="96" rx="30" fill="#c79e65"/>
      <rect x="190" y="160" width="300" height="92" rx="28" fill="#dcc29b"/>
      <rect x="130" y="190" width="54" height="146" rx="18" fill="#b17a3f"/>
      <rect x="496" y="190" width="54" height="146" rx="18" fill="#b17a3f"/>
      <rect x="174" y="330" width="18" height="56" rx="8" fill="#2f2118"/>
      <rect x="488" y="330" width="18" height="56" rx="8" fill="#2f2118"/>
    `;
  }

  if (category === "bed") {
    return `
      <rect x="132" y="210" width="416" height="126" rx="24" fill="#c79e65"/>
      <rect x="148" y="188" width="384" height="92" rx="22" fill="#f2e4d2"/>
      <rect x="132" y="130" width="416" height="94" rx="26" fill="#8d613c"/>
      <rect x="182" y="206" width="116" height="42" rx="18" fill="#fff7ee"/>
      <rect x="382" y="206" width="116" height="42" rx="18" fill="#fff7ee"/>
    `;
  }

  if (category === "dining_table") {
    return `
      <rect x="138" y="182" width="404" height="34" rx="17" fill="#d0a26d"/>
      <rect x="188" y="214" width="32" height="148" rx="12" fill="#6b4730"/>
      <rect x="460" y="214" width="32" height="148" rx="12" fill="#6b4730"/>
      <rect x="104" y="228" width="66" height="104" rx="16" fill="#3b2b20"/>
      <rect x="510" y="228" width="66" height="104" rx="16" fill="#3b2b20"/>
      <rect x="110" y="188" width="54" height="50" rx="12" fill="#f4e7d7"/>
      <rect x="516" y="188" width="54" height="50" rx="12" fill="#f4e7d7"/>
    `;
  }

  if (category === "wardrobe") {
    return `
      <rect x="178" y="108" width="324" height="254" rx="22" fill="#c79e65"/>
      <rect x="194" y="124" width="144" height="222" rx="18" fill="#dabb92"/>
      <rect x="342" y="124" width="144" height="222" rx="18" fill="#b27d45"/>
      <rect x="330" y="164" width="8" height="144" rx="4" fill="#2d2016"/>
      <rect x="342" y="210" width="10" height="42" rx="4" fill="#f4e7d7"/>
      <rect x="468" y="210" width="10" height="42" rx="4" fill="#f4e7d7"/>
    `;
  }

  return `
    <rect x="248" y="246" width="168" height="58" rx="24" fill="#c79e65"/>
    <rect x="248" y="164" width="168" height="94" rx="22" fill="#ddc29a"/>
    <rect x="230" y="182" width="24" height="122" rx="10" fill="#8c623a"/>
    <rect x="410" y="182" width="24" height="122" rx="10" fill="#8c623a"/>
    <rect x="266" y="304" width="16" height="64" rx="8" fill="#2f2118"/>
    <rect x="382" y="304" width="16" height="64" rx="8" fill="#2f2118"/>
  `;
}

function buildPosterSvg(item: FurnitureItem) {
  const title = item.name.replace(/&/g, "&amp;");
  const brand = (item.brand || "RoomViz").replace(/&/g, "&amp;");
  const label = categoryLabels[item.category] || "Furniture";

  return `
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 520" role="img" aria-label="${title}">
      <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#17120d" />
          <stop offset="55%" stop-color="#2b1d13" />
          <stop offset="100%" stop-color="#0e0b08" />
        </linearGradient>
        <linearGradient id="halo" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#ddb57b" stop-opacity="0.9" />
          <stop offset="100%" stop-color="#b97a38" stop-opacity="0.3" />
        </linearGradient>
      </defs>
      <rect width="680" height="520" rx="36" fill="url(#bg)" />
      <circle cx="510" cy="96" r="120" fill="url(#halo)" opacity="0.35" />
      <rect x="30" y="30" width="620" height="460" rx="28" fill="none" stroke="rgba(221,181,123,0.24)" />
      <rect x="66" y="378" width="548" height="8" rx="4" fill="#594334" opacity="0.7" />
      ${createSilhouette(item.category)}
      <text x="72" y="82" fill="#ddb57b" font-family="DM Sans, Arial, sans-serif" font-size="18" letter-spacing="4">${brand.toUpperCase()}</text>
      <text x="72" y="124" fill="#f5f0e8" font-family="Cormorant Garamond, Georgia, serif" font-size="46">${title}</text>
      <text x="72" y="156" fill="#a89c8b" font-family="DM Sans, Arial, sans-serif" font-size="20">${label} • Beta catalog preview</text>
    </svg>
  `;
}

export function formatPrice(value: number | null) {
  if (value === null) {
    return "Price on request";
  }

  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0
  }).format(value);
}

export function prettyCategory(category: string) {
  return categoryLabels[category] || category.replaceAll("_", " ");
}

export function buildAmazonSearchUrl(name: string) {
  return `https://www.amazon.in/s?k=${encodeURIComponent(name)}`;
}

export function resolveShopUrl(item: FurnitureItem) {
  if (item.affiliate_url && !item.affiliate_url.includes("MOCK")) {
    return item.affiliate_url;
  }
  return buildAmazonSearchUrl(item.name);
}

export function resolveModelUrl(item: FurnitureItem) {
  if (item.glb_url && !item.glb_url.includes("Astronaut.glb")) {
    return item.glb_url;
  }
  return categoryModels[item.category] || "/models/chair.glb";
}

export function resolveThumbnailUrl(item: FurnitureItem) {
  if (item.thumbnail_url && !item.thumbnail_url.includes("placehold.co")) {
    return item.thumbnail_url;
  }

  return `data:image/svg+xml;charset=UTF-8,${encodeURIComponent(buildPosterSvg(item))}`;
}
