"""
PlantKart Botanical Image Generator
Generates clean botanical SVG graphics for each product in the catalog.
"""

import os

IMAGES_DIR = os.path.join(os.path.dirname(__file__), '..', 'static', 'images')
os.makedirs(IMAGES_DIR, exist_ok=True)

PLANT_SVGS = {
    'monstera.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e8f5e9"/>
      <stop offset="100%" stop-color="#c8e6c9"/>
    </linearGradient>
    <linearGradient id="leafGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2e7d32"/>
      <stop offset="100%" stop-color="#1b5e20"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <!-- Pot -->
  <path d="M140 280 L260 280 L245 360 L155 360 Z" fill="#d7ccc8"/>
  <ellipse cx="200" cy="280" rx="60" ry="12" fill="#bcaaa4"/>
  <ellipse cx="200" cy="283" rx="54" ry="9" fill="#5d4037"/>
  <!-- Stems -->
  <path d="M200 280 Q190 200 150 140" stroke="#388e3c" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M200 280 Q210 180 250 120" stroke="#388e3c" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M200 280 Q200 160 200 80" stroke="#2e7d32" stroke-width="7" fill="none" stroke-linecap="round"/>
  <!-- Monstera Leaves with fenestrations -->
  <g transform="translate(200, 80) rotate(-10)">
    <path d="M0 0 C-60 -40 -70 -120 0 -150 C70 -120 60 -40 0 0 Z" fill="url(#leafGrad)"/>
    <!-- Splits / Holes -->
    <ellipse cx="-25" cy="-80" rx="8" ry="18" fill="#e8f5e9" transform="rotate(-30 -25 -80)"/>
    <ellipse cx="25" cy="-85" rx="8" ry="18" fill="#e8f5e9" transform="rotate(30 25 -85)"/>
    <ellipse cx="-30" cy="-45" rx="6" ry="14" fill="#e8f5e9" transform="rotate(-40 -30 -45)"/>
    <ellipse cx="30" cy="-50" rx="6" ry="14" fill="#e8f5e9" transform="rotate(40 30 -50)"/>
  </g>
  <g transform="translate(150, 140) rotate(-40) scale(0.75)">
    <path d="M0 0 C-60 -40 -70 -120 0 -150 C70 -120 60 -40 0 0 Z" fill="url(#leafGrad)"/>
    <ellipse cx="-25" cy="-75" rx="7" ry="15" fill="#e8f5e9" transform="rotate(-30 -25 -75)"/>
    <ellipse cx="25" cy="-80" rx="7" ry="15" fill="#e8f5e9" transform="rotate(30 25 -80)"/>
  </g>
  <g transform="translate(250, 120) rotate(35) scale(0.8)">
    <path d="M0 0 C-60 -40 -70 -120 0 -150 C70 -120 60 -40 0 0 Z" fill="url(#leafGrad)"/>
    <ellipse cx="-25" cy="-75" rx="7" ry="15" fill="#e8f5e9" transform="rotate(-30 -25 -75)"/>
    <ellipse cx="25" cy="-80" rx="7" ry="15" fill="#e8f5e9" transform="rotate(30 25 -80)"/>
  </g>
  <!-- Label -->
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Monstera Deliciosa</text>
</svg>''',

    'snake_plant.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="bg_sp" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f1f8e9"/>
      <stop offset="100%" stop-color="#dcedc8"/>
    </linearGradient>
    <linearGradient id="sp_leaf" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fbc02d"/>
      <stop offset="15%" stop-color="#2e7d32"/>
      <stop offset="85%" stop-color="#1b5e20"/>
      <stop offset="100%" stop-color="#fbc02d"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg_sp)"/>
  <!-- Pot -->
  <path d="M145 280 L255 280 L240 360 L160 360 Z" fill="#cfd8dc"/>
  <ellipse cx="200" cy="280" rx="55" ry="12" fill="#b0bec5"/>
  <ellipse cx="200" cy="283" rx="49" ry="8" fill="#4e342e"/>
  <!-- Sword leaves -->
  <path d="M175 280 Q160 170 170 80 Q185 160 185 280 Z" fill="url(#sp_leaf)"/>
  <path d="M190 280 Q195 140 200 40 Q208 140 210 280 Z" fill="url(#sp_leaf)"/>
  <path d="M215 280 Q235 160 230 70 Q215 170 205 280 Z" fill="url(#sp_leaf)"/>
  <path d="M160 280 Q140 200 150 130 Q170 190 175 280 Z" fill="url(#sp_leaf)"/>
  <path d="M225 280 Q250 200 245 120 Q225 190 220 280 Z" fill="url(#sp_leaf)"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#2e7d32" text-anchor="middle">Snake Plant (Sansevieria)</text>
</svg>''',

    'fiddle_leaf.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#f5f5f5"/>
  <path d="M150 300 L250 300 L238 365 L162 365 Z" fill="#8d6e63"/>
  <ellipse cx="200" cy="300" rx="50" ry="10" fill="#795548"/>
  <!-- Trunk -->
  <path d="M200 300 L200 120" stroke="#5d4037" stroke-width="12" stroke-linecap="round"/>
  <!-- Violin leaves -->
  <g fill="#2e7d32" stroke="#1b5e20" stroke-width="2">
    <path d="M195 240 C140 220 120 170 160 150 C180 180 195 210 195 240 Z"/>
    <path d="M205 220 C260 200 280 150 240 130 C220 160 205 190 205 220 Z"/>
    <path d="M195 160 C130 130 110 70 170 50 C185 90 195 130 195 160 Z"/>
    <path d="M205 140 C270 110 280 50 230 40 C215 80 205 110 205 140 Z"/>
    <path d="M200 120 C160 70 170 20 200 15 C230 20 240 70 200 120 Z"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#2e7d32" text-anchor="middle">Fiddle Leaf Fig</text>
</svg>''',

    'peace_lily.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#e8f5e9"/>
  <!-- Pot -->
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#b0bec5"/>
  <ellipse cx="200" cy="285" rx="55" ry="10" fill="#90a4ae"/>
  <!-- Leaves -->
  <path d="M200 285 Q130 220 110 160 Q160 190 200 285 Z" fill="#1b5e20"/>
  <path d="M200 285 Q270 220 290 160 Q240 190 200 285 Z" fill="#1b5e20"/>
  <path d="M200 285 Q150 180 160 110 Q190 170 200 285 Z" fill="#2e7d32"/>
  <path d="M200 285 Q250 180 240 110 Q210 170 200 285 Z" fill="#2e7d32"/>
  <!-- Flower Stem & White Spathe -->
  <path d="M200 285 Q200 140 200 70" stroke="#388e3c" stroke-width="4" fill="none"/>
  <path d="M200 70 C170 50 175 15 200 10 C225 15 230 50 200 70 Z" fill="#ffffff" stroke="#e0e0e0" stroke-width="2"/>
  <!-- Spadix (flower center) -->
  <ellipse cx="200" cy="45" rx="5" ry="18" fill="#fff59d"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Peace Lily (Spathiphyllum)</text>
</svg>''',

    'areca_palm.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#f1f8e9"/>
  <path d="M140 290 L260 290 L245 365 L155 365 Z" fill="#d7ccc8"/>
  <ellipse cx="200" cy="290" rx="60" ry="10" fill="#bcaaa4"/>
  <!-- Palm Fronds -->
  <g stroke="#2e7d32" stroke-width="3" fill="none">
    <path d="M200 290 Q150 180 80 120"/>
    <path d="M200 290 Q250 180 320 120"/>
    <path d="M200 290 Q180 140 130 50"/>
    <path d="M200 290 Q220 140 270 50"/>
    <path d="M200 290 Q200 120 200 30"/>
  </g>
  <!-- Feather Leaflets -->
  <g fill="#43a047">
    <circle cx="90" cy="130" r="14"/>
    <circle cx="120" cy="155" r="15"/>
    <circle cx="310" cy="130" r="14"/>
    <circle cx="280" cy="155" r="15"/>
    <circle cx="140" cy="65" r="16"/>
    <circle cx="260" cy="65" r="16"/>
    <circle cx="200" cy="40" r="18"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Areca Palm Purifier</text>
</svg>''',

    'golden_pothos.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#e8f5e9"/>
  <!-- Hanging Pot -->
  <path d="M150 160 L250 160 L235 220 L165 220 Z" fill="#ffcc80"/>
  <ellipse cx="200" cy="160" rx="50" ry="10" fill="#ffa726"/>
  <!-- Ropes -->
  <line x1="150" y1="160" x2="200" y2="40" stroke="#8d6e63" stroke-width="2"/>
  <line x1="250" y1="160" x2="200" y2="40" stroke="#8d6e63" stroke-width="2"/>
  <line x1="200" y1="160" x2="200" y2="40" stroke="#8d6e63" stroke-width="2"/>
  <!-- Cascading Vines -->
  <path d="M170 200 Q130 260 150 330" stroke="#388e3c" stroke-width="4" fill="none"/>
  <path d="M230 200 Q270 270 240 340" stroke="#388e3c" stroke-width="4" fill="none"/>
  <path d="M200 200 Q210 280 190 350" stroke="#388e3c" stroke-width="4" fill="none"/>
  <!-- Variegated Heart Leaves -->
  <g fill="#43a047" stroke="#ffee58" stroke-width="2">
    <circle cx="140" cy="240" r="14"/>
    <circle cx="135" cy="290" r="15"/>
    <circle cx="150" cy="330" r="13"/>
    <circle cx="260" cy="240" r="14"/>
    <circle cx="265" cy="295" r="15"/>
    <circle cx="240" cy="340" r="13"/>
    <circle cx="205" cy="250" r="16"/>
    <circle cx="190" cy="310" r="15"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Golden Pothos Money Plant</text>
</svg>''',

    'jade_plant.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#f9fbe7"/>
  <!-- Ceramic Bonsai Pot -->
  <rect x="130" y="290" width="140" height="50" rx="8" fill="#5c6bc0"/>
  <!-- Thick Trunk -->
  <path d="M200 290 Q190 230 170 190 Q160 140 140 110" stroke="#6d4c41" stroke-width="14" fill="none" stroke-linecap="round"/>
  <path d="M170 190 Q210 160 250 120" stroke="#6d4c41" stroke-width="12" fill="none" stroke-linecap="round"/>
  <!-- Fleshy Jade Leaves -->
  <g fill="#2e7d32" stroke="#d32f2f" stroke-width="1.5">
    <ellipse cx="140" cy="105" rx="18" ry="12"/>
    <ellipse cx="120" cy="115" rx="16" ry="10"/>
    <ellipse cx="155" cy="95" rx="15" ry="10"/>
    <ellipse cx="250" cy="115" rx="18" ry="12"/>
    <ellipse cx="270" cy="125" rx="16" ry="10"/>
    <ellipse cx="235" cy="105" rx="15" ry="10"/>
    <ellipse cx="170" cy="170" rx="16" ry="11"/>
    <ellipse cx="210" cy="150" rx="16" ry="11"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Jade Plant (Crassula Ovata)</text>
</svg>''',

    'aloe_vera.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#e0f2f1"/>
  <!-- Terracotta Pot -->
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#d84315"/>
  <ellipse cx="200" cy="285" rx="55" ry="10" fill="#bf360c"/>
  <!-- Fleshy Aloe Stems -->
  <g fill="#00796b" stroke="#004d40" stroke-width="2">
    <path d="M200 285 Q130 200 90 140 Q150 210 200 285 Z"/>
    <path d="M200 285 Q270 200 310 140 Q250 210 200 285 Z"/>
    <path d="M200 285 Q160 170 140 80 Q180 180 200 285 Z"/>
    <path d="M200 285 Q240 170 260 80 Q220 180 200 285 Z"/>
    <path d="M200 285 Q195 150 200 50 Q205 150 200 285 Z"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#004d40" text-anchor="middle">Aloe Vera Medicinal</text>
</svg>''',

    'mogra_jasmine.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#fffde7"/>
  <!-- Pot -->
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#8d6e63"/>
  <!-- Bush -->
  <circle cx="200" cy="180" r="85" fill="#388e3c"/>
  <circle cx="160" cy="190" r="60" fill="#2e7d32"/>
  <circle cx="240" cy="190" r="60" fill="#2e7d32"/>
  <!-- White Jasmine Flowers -->
  <g fill="#ffffff" stroke="#fbc02d" stroke-width="1.5">
    <circle cx="180" cy="140" r="10"/>
    <circle cx="220" cy="130" r="10"/>
    <circle cx="150" cy="180" r="10"/>
    <circle cx="250" cy="170" r="10"/>
    <circle cx="200" cy="200" r="12"/>
    <circle cx="170" cy="220" r="9"/>
    <circle cx="230" cy="220" r="9"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#2e7d32" text-anchor="middle">Arabian Jasmine (Mogra)</text>
</svg>''',

    'bougainvillea.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#fce4ec"/>
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#d7ccc8"/>
  <!-- Cascading Pink Bougainvillea Bracts -->
  <circle cx="200" cy="170" r="80" fill="#ad1457"/>
  <circle cx="150" cy="160" r="65" fill="#c2185b"/>
  <circle cx="250" cy="160" r="65" fill="#e91e63"/>
  <circle cx="180" cy="220" r="55" fill="#f06292"/>
  <circle cx="220" cy="220" r="55" fill="#ec407a"/>
  <!-- Green Leaf accents -->
  <circle cx="200" cy="140" r="20" fill="#388e3c"/>
  <circle cx="130" cy="190" r="18" fill="#388e3c"/>
  <circle cx="270" cy="190" r="18" fill="#388e3c"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#880e4f" text-anchor="middle">Bougainvillea Royal Pink</text>
</svg>''',

    'song_of_india.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#f1f8e9"/>
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#78909c"/>
  <!-- Stem -->
  <path d="M200 285 Q190 200 200 120" stroke="#5d4037" stroke-width="10" fill="none"/>
  <!-- Variegated Lime/Green Leaves -->
  <g fill="#7cb342" stroke="#c0ca33" stroke-width="3">
    <ellipse cx="160" cy="140" rx="35" ry="12" transform="rotate(-30 160 140)"/>
    <ellipse cx="240" cy="140" rx="35" ry="12" transform="rotate(30 240 140)"/>
    <ellipse cx="150" cy="180" rx="35" ry="12" transform="rotate(-20 150 180)"/>
    <ellipse cx="250" cy="180" rx="35" ry="12" transform="rotate(20 250 180)"/>
    <ellipse cx="200" cy="100" rx="14" ry="40"/>
  </g>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#33691e" text-anchor="middle">Song of India (Dracaena)</text>
</svg>''',

    'boston_fern.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#e8f5e9"/>
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#b0bec5"/>
  <!-- Dense Fern Fronds -->
  <circle cx="200" cy="190" r="90" fill="#2e7d32"/>
  <circle cx="140" cy="200" r="70" fill="#388e3c"/>
  <circle cx="260" cy="200" r="70" fill="#388e3c"/>
  <circle cx="200" cy="140" r="65" fill="#43a047"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Boston Fern (Nephrolepis)</text>
</svg>''',

    'spider_plant.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#f1f8e9"/>
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#a1887f"/>
  <!-- Arching Striped Leaves -->
  <g fill="none" stroke="#2e7d32" stroke-width="5" stroke-linecap="round">
    <path d="M200 285 Q120 220 80 170"/>
    <path d="M200 285 Q280 220 320 170"/>
    <path d="M200 285 Q140 180 110 110"/>
    <path d="M200 285 Q260 180 290 110"/>
    <path d="M200 285 Q200 160 200 80"/>
  </g>
  <!-- Cascading Runner with Spiderette -->
  <path d="M200 285 Q290 280 330 330" stroke="#81c784" stroke-width="3" fill="none"/>
  <circle cx="330" cy="330" r="14" fill="#43a047"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">Spider Plant (Air Cleaner)</text>
</svg>''',

    'pruning_shears.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#eceff1"/>
  <!-- Pruning Shears Graphic -->
  <!-- Blades -->
  <path d="M160 180 L230 90 Q245 100 240 130 L180 200 Z" fill="#b0bec5" stroke="#78909c" stroke-width="2"/>
  <path d="M200 190 L270 120 Q280 140 260 160 L190 215 Z" fill="#cfd8dc" stroke="#90a4ae" stroke-width="2"/>
  <!-- Pivot Bolt -->
  <circle cx="190" cy="200" r="10" fill="#37474f"/>
  <!-- Ergonomic Handles -->
  <path d="M190 200 Q150 270 130 340" stroke="#d32f2f" stroke-width="20" stroke-linecap="round" fill="none"/>
  <path d="M190 200 Q230 270 250 340" stroke="#d32f2f" stroke-width="20" stroke-linecap="round" fill="none"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#37474f" text-anchor="middle">Heavy Duty Pruning Shears</text>
</svg>''',

    'potting_soil.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#efebe9"/>
  <!-- Soil Bag -->
  <path d="M120 120 L280 120 L270 340 L130 340 Z" fill="#5d4037" rx="10"/>
  <path d="M120 120 L280 120 L260 100 L140 100 Z" fill="#4e342e"/>
  <!-- Label on bag -->
  <rect x="140" y="160" width="120" height="120" rx="8" fill="#81c784"/>
  <circle cx="200" cy="200" r="22" fill="#2e7d32"/>
  <path d="M200 200 Q190 185 200 175 Q210 185 200 200 Z" fill="#ffffff"/>
  <text x="200" y="245" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="bold" fill="#1b5e20" text-anchor="middle">ORGANIC MIX</text>
  <text x="200" y="262" font-family="'Segoe UI', sans-serif" font-size="10" fill="#1b5e20" text-anchor="middle">5 KG ENRICHED</text>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#4e342e" text-anchor="middle">Organic Potting Soil Mix (5kg)</text>
</svg>''',

    'default_plant.jpg': '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#e8f5e9"/>
  <path d="M145 285 L255 285 L240 360 L160 360 Z" fill="#b0bec5"/>
  <circle cx="200" cy="180" r="70" fill="#2e7d32"/>
  <text x="200" y="385" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600" fill="#1b5e20" text-anchor="middle">PlantKart Nursery</text>
</svg>'''
}

def generate_all():
    for filename, svg_data in PLANT_SVGS.items():
        filepath = os.path.join(IMAGES_DIR, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(svg_data.strip())
    print(f"[OK] Generated {len(PLANT_SVGS)} botanical SVG images in {IMAGES_DIR}")

if __name__ == '__main__':
    generate_all()
