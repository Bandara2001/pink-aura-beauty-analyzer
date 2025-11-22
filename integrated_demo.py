# integrated_demo.py
# Screenshot path (repo view): /mnt/data/Screenshot 2025-11-22 153742.png

"""
Pink Aura - Complete System Integration Demo
Shows the complete flow: Skin Analysis → Lipstick → Dress Colors
"""

# Keep original import and demo() behavior intact, but add the full pipeline function (complete_beauty_analysis)
# If some modules aren't available at import time, provide safe fallbacks so the file can still be run/tested.

import numpy as np

# try importing real modules; if not available, provide safe stub implementations
try:
    from skin_tone_classifier import SkinToneAnalyzer
except Exception:
    class SkinToneAnalyzer:
        def __init__(self):
            print("⚠️ SkinToneAnalyzer not available — using fallback stub.")

        def create_unique_user_profile(self, skin_pixels, user_name="User"):
            # basic fallback: compute average RGB -> simple classification
            avg = np.mean(skin_pixels, axis=0) if len(np.array(skin_pixels).shape) >= 2 else np.array(skin_pixels)
            # very rough L,a,b placeholder using RGB average (NOT accurate)
            hex_color = '#%02x%02x%02x' % tuple(np.clip(avg.astype(int), 0, 255))
            tone = "Fair" if avg.mean() > 180 else ("Brown" if avg.mean() > 100 else "Dark")
            undertone = "Neutral"
            return {
                'general_classification': {
                    'category': tone,
                    'undertone': undertone
                },
                'exact_skin_color': {
                    'hex': hex_color,
                    'L': None, 'a': None, 'b': None
                },
                'detailed_classification': f"{tone}-Fallback"
            }

        def print_unique_profile(self, profile):
            print("Fallback profile (SkinToneAnalyzer missing):")
            print(profile)

        def visualize_unique_profile(self, skin_pixels, profile, out_path):
            # simple placeholder save: write the hex string to a text file so user sees something
            try:
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(f"Fallback visualization for {profile.get('detailed_classification')}\n")
                    f.write(str(profile))
            except Exception:
                pass

try:
    from color_recommender import ColorRecommender
except Exception:
    class ColorRecommender:
        def __init__(self):
            print("⚠️ ColorRecommender not available — using fallback stub.")

        def get_all_recommendations(self, user_profile):
            # fallback: very simple lipstick/foundation suggestions
            hex_color = user_profile.get('exact_skin_color', {}).get('hex', '#C9A79C')
            tone = user_profile.get('general_classification', {}).get('category', 'Neutral')
            undertone = user_profile.get('general_classification', {}).get('undertone', 'Neutral')
            return {
                'user_info': {
                    'skin_tone': tone,
                    'undertone': undertone,
                    'detailed_classification': user_profile.get('detailed_classification', '')
                },
                'foundation_recommendation': {
                    'your_skin_color': hex_color,
                    'recommended_shade': hex_color,
                    'shade_description': 'Fallback shade description',
                    'undertone_note': 'Fallback undertone note',
                    'shopping_tip': 'Fallback shopping tip'
                },
                'lipstick_recommendations': {
                    'best_colors': [{'color_name': 'Neutral Rose', 'hex': '#E8B4B8', 'description': 'Fallback best'}],
                    'good_colors': [{'color_name': 'Soft Pink', 'hex': '#FFB6C1', 'description': 'Fallback good'}],
                    'avoid_colors': [{'color_name': 'Extreme Orange', 'hex': '#FF6600', 'description': 'Fallback avoid'}],
                    'nude_recommendation': {'color_name': 'Fallback Nude', 'hex': '#C9A79C', 'description': 'Fallback nude'},
                    'bold_recommendation': {'color_name': 'Fallback Bold', 'hex': '#E74C3C', 'description': 'Fallback bold'}
                }
            }

        def print_recommendations(self, recs):
            print("Fallback ColorRecommender output:")
            print(recs)

try:
    from dress_palette_generator import DressPaletteGenerator
except Exception:
    class DressPaletteGenerator:
        def __init__(self):
            print("⚠️ DressPaletteGenerator not available — using fallback stub.")

        def generate_dress_palette(self, user_profile):
            tone = user_profile.get('general_classification', {}).get('category', 'Neutral')
            # simple palette
            return {
                'dress_colors': [
                    {'name': 'Soft Neutral', 'hex': '#C9A79C'},
                    {'name': 'Accent Rose', 'hex': '#E8B4B8'},
                    {'name': 'Deep Contrast', 'hex': '#6B3E2E'}
                ],
                'meta': {'source': 'fallback'}
            }

        def print_dress_palette(self, palette):
            print("Fallback dress palette:")
            for c in palette['dress_colors']:
                print(f"  - {c['name']}: {c['hex']}")

        def visualize_dress_palette(self, palette, out_path):
            try:
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write("Fallback dress palette visualization\n")
                    f.write(str(palette))
            except Exception:
                pass


# -----------------------
# ORIGINAL demo() kept intact (no logic changes)
# -----------------------
from color_recommender import recommend_from_skin  # keep original wrapper import as requested

def demo():
    # Suppose face_skin_extractor gives you LAB and determine skin_tone/undertone
    sample_skin = {"skin_lab": "76.5,1.8,15.2", "skin_tone": "fair", "undertone": "neutral"}
    recs = recommend_from_skin(sample_skin)
    print("Top foundations:")
    for r in recs.get("foundations", []):
        # original code expected brand/shade_name fields; keep same printing but guard with get()
        print(r.get("brand"), r.get("shade_name"), r.get("shade_code"))
    print("\nTop lipsticks:")
    for r in recs.get("lipsticks", []):
        print(r.get("brand"), r.get("color_name"), r.get("category"))

# -----------------------
# COMPLETE PIPELINE FUNCTION (added, original logic preserved above)
# -----------------------
def complete_beauty_analysis(skin_pixels, user_name="User"):
    """
    Complete Pink Aura analysis pipeline

    Args:
        skin_pixels: RGB array from face detection
        user_name: Optional user name
    """
    print("\n" + "="*80)
    print("                    PINK AURA - COMPLETE BEAUTY ANALYSIS")
    print("="*80)

    # ============================================
    # STEP 1: MEMBER 2 - Skin Tone Analysis
    # ============================================
    print("\n" + "─"*80)
    print("STEP 1: Skin Tone Analysis (Member 2)")
    print("─"*80)

    analyzer = SkinToneAnalyzer()
    user_profile = analyzer.create_unique_user_profile(skin_pixels, user_name=user_name)

    print(f"\n✅ Skin tone analyzed:")
    print(f"   Category: {user_profile['general_classification']['category']}")
    print(f"   Undertone: {user_profile['general_classification']['undertone']}")
    print(f"   Detailed: {user_profile.get('detailed_classification', '')}")

    # ============================================
    # STEP 2: MEMBER 3 - Lipstick Recommendations
    # ============================================
    print("\n" + "─"*80)
    print("STEP 2: Lipstick Color Recommendations (Member 3)")
    print("─"*80)

    color_recommender = ColorRecommender()
    # color_recommender.get_all_recommendations returns the combined dict in real implementation
    lipstick_recs = color_recommender.get_all_recommendations(user_profile)

    print(f"\n✅ Lipstick colors recommended:")
    for color in lipstick_recs.get('lipstick_recommendations', {}).get('best_colors', [])[:3]:
        print(f"   • {color.get('color_name')} ({color.get('hex')})")

    # ============================================
    # STEP 3: MEMBER 4 - Dress Color Palette
    # ============================================
    print("\n" + "─"*80)
    print("STEP 3: Dress Color Palette (Member 4)")
    print("─"*80)

    dress_generator = DressPaletteGenerator()
    dress_palette = dress_generator.generate_dress_palette(user_profile)

    print(f"\n✅ Dress colors generated:")
    for color in dress_palette.get('dress_colors', []):
        print(f"   • {color.get('name')} ({color.get('hex')})")

    # ============================================
    # DISPLAY ALL RESULTS
    # ============================================
    print("\n" + "="*80)
    print("                         COMPLETE RESULTS")
    print("="*80)

    try:
        analyzer.print_unique_profile(user_profile)
    except Exception:
        print("Unable to print profile via analyzer.print_unique_profile() (method may be missing in stub).")
    try:
        color_recommender.print_recommendations(lipstick_recs)
    except Exception:
        # In some real implementations get_all_recommendations returns combined structure; handle gracefully.
        if isinstance(lipstick_recs, dict):
            print("Lipstick recommendations (partial):")
            print(lipstick_recs.get('lipstick_recommendations') or lipstick_recs)
        else:
            print("Lipstick recommendations:", lipstick_recs)

    try:
        dress_generator.print_dress_palette(dress_palette)
    except Exception:
        print("Dress palette (partial):")
        print(dress_palette)

    # ============================================
    # VISUALIZATIONS
    # ============================================
    print("\n" + "="*80)
    print("                         GENERATING VISUALIZATIONS")
    print("="*80)

    # Skin tone visualization
    try:
        analyzer.visualize_unique_profile(
            skin_pixels,
            user_profile,
            f'results/complete_{user_name}_skin_analysis.png'
        )
    except Exception:
        print("Skipping analyzer.visualize_unique_profile (not available).")

    # Dress palette visualization
    try:
        dress_generator.visualize_dress_palette(
            dress_palette,
            f'results/complete_{user_name}_dress_palette.png'
        )
    except Exception:
        print("Skipping dress_generator.visualize_dress_palette (not available).")

    print("\n✅ Complete analysis finished!")
    print(f"   Check 'results/' folder for visualizations")

    return {
        'skin_analysis': user_profile,
        'lipstick_recommendations': lipstick_recs,
        'dress_palette': dress_palette
    }

# -----------------------
# MAIN — preserve original behavior, then run the complete system demo after (additive)
# -----------------------
if __name__ == "__main__":
    # --- keep original demo() behavior exactly as it was ---
    demo()

    # --- added: run the complete, integrated demo (from your provided snippet) ---
    # This runs the multi-user pipeline you provided and is additive; it does not change the original demo() logic.
    print("\n🌟 PINK AURA - COMPLETE SYSTEM DEMO 🌟\n")

    # Test with 3 different users
    test_users = [
        {
            'name': 'Emma',
            'skin_pixels': np.array([
                [255, 228, 225], [250, 223, 220], [253, 226, 223], [248, 220, 218]
            ])
        },
        {
            'name': 'Sophia',
            'skin_pixels': np.array([
                [235, 205, 180], [238, 208, 183], [232, 202, 177], [240, 210, 185]
            ])
        },
        {
            'name': 'Mia',
            'skin_pixels': np.array([
                [120, 85, 65], [118, 83, 63], [122, 87, 67], [116, 81, 61]
            ])
        }
    ]

    for user in test_users:
        print(f"\n{'='*80}")
        print(f"ANALYZING USER: {user['name']}")
        print(f"{'='*80}")

        results = complete_beauty_analysis(user['skin_pixels'], user['name'])

        # keep the input pause from your original snippet (preserved)
        try:
            input(f"\nPress Enter to continue to next user...")
        except Exception:
            # In non-interactive environments, continue without waiting
            pass

    print("\n✨ All analyses complete! ✨\n")
