"""
Pink Aura - Complete System Integration Demo
Shows the complete flow: Skin Analysis → Lipstick → Dress Colors
"""

import numpy as np
from skin_tone_classifier import SkinToneAnalyzer
from color_recommender import ColorRecommender
from dress_palette_generator import DressPaletteGenerator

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
    print(f"   Detailed: {user_profile['detailed_classification']}")
    
    # ============================================
    # STEP 2: MEMBER 3 - Lipstick Recommendations
    # ============================================
    print("\n" + "─"*80)
    print("STEP 2: Lipstick Color Recommendations (Member 3)")
    print("─"*80)
    
    color_recommender = ColorRecommender()
    lipstick_recs = color_recommender.get_all_recommendations(user_profile)
    
    print(f"\n✅ Lipstick colors recommended:")
    for color in lipstick_recs['lipstick_recommendations']['best_colors'][:3]:
        print(f"   • {color['color_name']} ({color['hex']})")
    
    # ============================================
    # STEP 3: MEMBER 4 - Dress Color Palette
    # ============================================
    print("\n" + "─"*80)
    print("STEP 3: Dress Color Palette (Member 4)")
    print("─"*80)
    
    dress_generator = DressPaletteGenerator()
    dress_palette = dress_generator.generate_dress_palette(user_profile)
    
    print(f"\n✅ Dress colors generated:")
    for color in dress_palette['dress_colors']:
        print(f"   • {color['name']} ({color['hex']})")
    
    # ============================================
    # DISPLAY ALL RESULTS
    # ============================================
    print("\n" + "="*80)
    print("                         COMPLETE RESULTS")
    print("="*80)
    
    analyzer.print_unique_profile(user_profile)
    color_recommender.print_recommendations(lipstick_recs)
    dress_generator.print_dress_palette(dress_palette)
    
    # ============================================
    # VISUALIZATIONS
    # ============================================
    print("\n" + "="*80)
    print("                         GENERATING VISUALIZATIONS")
    print("="*80)
    
    # Skin tone visualization
    analyzer.visualize_unique_profile(
        skin_pixels, 
        user_profile, 
        f'results/complete_{user_name}_skin_analysis.png'
    )
    
    # Dress palette visualization
    dress_generator.visualize_dress_palette(
        dress_palette, 
        f'results/complete_{user_name}_dress_palette.png'
    )
    
    print("\n✅ Complete analysis finished!")
    print(f"   Check 'results/' folder for visualizations")
    
    return {
        'skin_analysis': user_profile,
        'lipstick_recommendations': lipstick_recs,
        'dress_palette': dress_palette
    }


if __name__ == "__main__":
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
        
        input(f"\nPress Enter to continue to next user...")
    
    print("\n✨ All analyses complete! ✨\n")