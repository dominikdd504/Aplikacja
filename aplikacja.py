import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Ustawienia strony Streamlit
st.set_page_config(page_title="Mikołaj Generator", layout="centered")
st.title("Kreator Świętego Mikołaja 🎅")

# --- PANEL BOCZNY (KONTROLA) ---
st.sidebar.header("Ustawienia Mikołaja")

# 1. Wybór koloru skóry
skin_color = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#ffcdb2")

# 2. Wybór koloru stroju
suit_color = st.sidebar.color_picker("Wybierz kolor stroju Mikołaja", "#d62828")

# Automatyczne generowanie ciemniejszego odcienia do konturów i cieniowania ubrań
def get_darker_color(hex_color, factor=0.7):
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    dark_rgb = [max(0, int(c * factor)) for c in rgb]
    return '#{:02x}{:02x}{:02x}'.format(*dark_rgb)

suit_dark_color = get_darker_color(suit_color, 0.7)

# 3. Wybór liczby prezentów
num_gifts = st.sidebar.slider("Liczba prezentów w worku", min_value=0, max_value=5, value=2)

# 4. Wybór ilości płatków śniegu
snow_count = st.sidebar.slider("Liczba płatków śniegu", min_value=0, max_value=300, value=85)

# 5. Wybór koloru tła
sky_color = st.sidebar.color_picker("Wybierz kolor tła (nieba)", "#1a2a4a")

# --- GENEROWANIE WYKRESU ---
fig, ax = plt.subplots(figsize=(7.5, 9.5))
ax.set_xlim(-6.8, 6.2)
ax.set_ylim(-8.5, 7.0)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor(sky_color)

# --- 1. WOREK Z PREZENTAMI ---
sack = patches.Ellipse((-3.8, -2.0), width=4.2, height=5.2, angle=12, facecolor='#8d5b4c', edgecolor='#5c3a2e', linewidth=2, zorder=2)
sack_top = patches.Polygon([[-4.8, 0.4], [-2.7, 0.1], [-3.2, -0.6], [-4.4, -0.4]], closed=True, facecolor='#8d5b4c', edgecolor='#5c3a2e', linewidth=1.5, zorder=2)
sack_rope = patches.Rectangle((-4.45, -0.45), width=1.3, height=0.2, angle=-8, facecolor='#fcbf49', zorder=3)

ax.add_patch(sack)
ax.add_patch(sack_top)
ax.add_patch(sack_rope)

# Definicje możliwych prezentów (maksymalnie 5)
all_gifts = [
    # prezent 1
    (patches.Rectangle((-5.4, 0.3), width=1.4, height=1.4, angle=15, facecolor='#2a9d8f', edgecolor='#1d1d1d', linewidth=1, zorder=1),
     patches.Rectangle((-4.85, 0.45), width=0.25, height=1.4, angle=15, facecolor='#fcbf49', zorder=1)),
    # prezent 2
    (patches.Rectangle((-4.3, 0.6), width=1.3, height=1.5, angle=-10, facecolor='#e76f51', edgecolor='#1d1d1d', linewidth=1, zorder=1),
     patches.Rectangle((-3.75, 0.5), width=0.25, height=1.5, angle=-10, facecolor='white', zorder=1)),
    # prezent 3
    (patches.Rectangle((-5.7, -0.8), width=1.2, height=1.2, angle=35, facecolor='#f4a261', edgecolor='#1d1d1d', linewidth=1, zorder=1),
     patches.Rectangle((-5.2, -0.6), width=0.2, height=1.2, angle=35, facecolor='#e76f51', zorder=1)),
    # prezent 4
    (patches.Rectangle((-4.9, 1.8), width=1.1, height=1.1, angle=-5, facecolor='#e9c46a', edgecolor='#1d1d1d', linewidth=1, zorder=1),
     patches.Rectangle((-4.45, 1.75), width=0.2, height=1.1, angle=-5, facecolor='#2a9d8f', zorder=1)),
    # prezent 5
    (patches.Rectangle((-3.4, 1.8), width=1.0, height=1.0, angle=20, facecolor='#e76f51', edgecolor='#1d1d1d', linewidth=1, zorder=1),
     patches.Rectangle((-3.0, 1.9), width=0.2, height=1.0, angle=20, facecolor='#f4a261', zorder=1))
]

# Dodawanie wybranej liczby prezentów
for i in range(min(num_gifts, len(all_gifts))):
    gift_shape, ribbon_shape = all_gifts[i]
    ax.add_patch(gift_shape)
    ax.add_patch(ribbon_shape)

# --- 2. NOGI I BUTY ---
leg_l = patches.Rectangle((-2.1, -6.8), width=1.4, height=2.2, facecolor=suit_color, edgecolor=suit_dark_color, linewidth=1.5, zorder=2)
boot_l = patches.FancyBboxPatch((-2.6, -7.8), width=2.0, height=1.1, boxstyle="round,pad=0.1,rounding_size=0.35", facecolor='#1d1d1d', edgecolor='#000000', linewidth=1.5, zorder=3)
boot_l_cuff = patches.Rectangle((-2.15, -6.9), width=1.5, height=0.35, facecolor='#2b2d42', zorder=4)

leg_r = patches.Rectangle((0.7, -6.8), width=1.4, height=2.2, facecolor=suit_color, edgecolor=suit_dark_color, linewidth=1.5, zorder=2)
boot_r = patches.FancyBboxPatch((0.6, -7.8), width=2.0, height=1.1, boxstyle="round,pad=0.1,rounding_size=0.35", facecolor='#1d1d1d', edgecolor='#000000', linewidth=1.5, zorder=3)
boot_r_cuff = patches.Rectangle((0.65, -6.9), width=1.5, height=0.35, facecolor='#2b2d42', zorder=4)

for p in [leg_l, boot_l, boot_l_cuff, leg_r, boot_r, boot_r_cuff]:
    ax.add_patch(p)

# --- 3. CIAŁO I PASEK ---
body = patches.Ellipse((0, -2.5), width=6.5, height=6.5, facecolor=suit_color, zorder=3)
belt = patches.Rectangle((-3.2, -2.8), width=6.4, height=0.8, facecolor='#1d1d1d', zorder=4)
buckle = patches.Rectangle((-0.8, -3.0), width=1.6, height=1.2, edgecolor='#fcbf49', facecolor='none', linewidth=4, zorder=5)
ax.add_patch(body)
ax.add_patch(belt)
ax.add_patch(buckle)

# --- 4. OBIE RĘCE ---
arm_l = patches.Ellipse((-2.2, -1.0), width=2.8, height=1.25, angle=145, facecolor=suit_dark_color, edgecolor=suit_dark_color, linewidth=1.5, zorder=5)
cuff_l = patches.FancyBboxPatch((-3.4, -0.55), width=0.55, height=1.15, boxstyle="round,pad=0.05", facecolor='white', zorder=6)
mitten_l = patches.Circle((-3.6, 0.05), radius=0.55, facecolor='#2b2d42', edgecolor='#1d1d1d', linewidth=1.5, zorder=6)

arm_r = patches.Ellipse((3.3, -0.4), width=3.0, height=1.3, angle=42, facecolor=suit_color, edgecolor=suit_dark_color, linewidth=1.5, zorder=5)
cuff_r = patches.Rectangle((4.0, 0.35), width=0.6, height=1.2, angle=-30, facecolor='white', edgecolor='#e9ecef', linewidth=1, zorder=6)
mitten_r = patches.Circle((4.65, 1.1), radius=0.55, facecolor='#2b2d42', edgecolor='#1d1d1d', linewidth=1.5, zorder=6)
thumb_r = patches.Circle((4.3, 1.4), radius=0.25, facecolor='#2b2d42', edgecolor='#1d1d1d', linewidth=1.2, zorder=6)

for p in [arm_l, cuff_l, mitten_l, arm_r, cuff_r, mitten_r, thumb_r]:
    ax.add_patch(p)

# --- 5. GŁOWA, BRODA, TWARZ I CZAPKA ---
face = patches.Circle((0, 1.5), radius=1.6, facecolor=skin_color, zorder=6)
ax.add_patch(face)

beard_coords = [
    (0, 0.2, 1.6), (-1.1, 0.6, 1.0), (1.1, 0.6, 1.0),
    (-0.7, -0.4, 1.1), (0.7, -0.4, 1.1), (0, -0.9, 1.1)
]
for bx, by, br in beard_coords:
    beard_part = patches.Circle((bx, by), radius=br, facecolor='white', zorder=7)
    ax.add_patch(beard_part)

mustache_l = patches.Ellipse((-0.55, 0.75), width=1.2, height=0.5, angle=-15, facecolor='#f8f9fa', edgecolor='#e9ecef', zorder=9)
mustache_r = patches.Ellipse((0.55, 0.75), width=1.2, height=0.5, angle=15, facecolor='#f8f9fa', edgecolor='#e9ecef', zorder=9)
ax.add_patch(mustache_l)
ax.add_patch(mustache_r)

nose = patches.Circle((0, 1.15), radius=0.35, facecolor='#e56b6f', zorder=10)
cheek_l = patches.Circle((-0.9, 1.2), radius=0.25, facecolor='#ffb4a2', alpha=0.7, zorder=8)
cheek_r = patches.Circle((0.9, 1.2), radius=0.25, facecolor='#ffb4a2', alpha=0.7, zorder=8)
ax.add_patch(nose)
ax.add_patch(cheek_l)
ax.add_patch(cheek_r)

eye_l = patches.Circle((-0.55, 1.7), radius=0.15, facecolor='#1d1d1d', zorder=8)
eye_r = patches.Circle((0.55, 1.7), radius=0.15, facecolor='#1d1d1d', zorder=8)
glint_l = patches.Circle((-0.5, 1.75), radius=0.05, facecolor='white', zorder=9)
glint_r = patches.Circle((0.6, 1.75), radius=0.05, facecolor='white', zorder=9)
ax.add_patch(eye_l)
ax.add_patch(eye_r)
ax.add_patch(glint_l)
ax.add_patch(glint_r)

hat_triangle = patches.Polygon([[-1.7, 2.3], [1.7, 2.3], [0.8, 5.2]], closed=True, facecolor=suit_color, zorder=8)
hat_trim = patches.FancyBboxPatch((-1.8, 2.1), width=3.6, height=0.6, boxstyle="round,pad=0.1", facecolor='white', zorder=9)
pompon = patches.Circle((0.9, 5.3), radius=0.45, facecolor='white', zorder=9)
ax.add_patch(hat_triangle)
ax.add_patch(hat_trim)
ax.add_patch(pompon)

# --- 6. ŚNIEG W TLE ---
if snow_count > 0:
    np.random.seed(42)
    snow_x = np.random.uniform(-6.8, 6.2, snow_count)
    snow_y = np.random.uniform(-8.5, 7.0, snow_count)
    ax.scatter(snow_x, snow_y, color='white', s=np.random.uniform(10, 50, snow_count), alpha=0.6, zorder=0)

plt.title("Wesołych Świąt!", color='white', fontsize=18, fontweight='bold', pad=10)
plt.tight_layout()

# Wyświetlenie obrazka w Streamlit
st.pyplot(fig)
