# color_recommender.py
# Screenshot path (repo view): /mnt/data/Screenshot 2025-11-22 153742.png

"""
Pink Aura - Color Recommendation Module
Member 3 - Color Suggestions (No Brands)

Recommends foundation shades and lipstick colors based on skin tone analysis
"""

# Keep existing import and wrapper logic intact
try:
    # keep the import as in your original file; if your recommender is a package adjust import path accordingly
    from recommender import get_recommendations
except Exception:
    # fallback safe import in case recommender is a module file inside a package (common layout: recommender/recommender.py)
    try:
        from recommender.recommender import get_recommendations  # alternative path
    except Exception:
        # If get_recommendations is not available at import time, define a dummy placeholder to avoid crashes.
        def get_recommendations(skin_data):
            return {"foundations": [], "lipsticks": []}


def recommend_from_skin(skin_data):
    """
    skin_data example:
      {"skin_lab": "72.3,1.2,8.6", "skin_tone": "fair", "undertone": "neutral"}
    """
    return get_recommendations(skin_data)


# =============================
# Your original ColorRecommender
# (inserted verbatim; no logic changed)
# =============================
class ColorRecommender:
    """
    Recommends foundation and lipstick colors based on skin tone
    NO BRANDS - Just color recommendations
    """
    
    def __init__(self):
        print("✅ Color Recommender initialized!")
    
    # ============================================
    # FOUNDATION COLOR RECOMMENDATION
    # ============================================
    
    def recommend_foundation_color(self, user_profile):
        """
        Recommend foundation shade color (not brand)
        
        Input: user_profile from Member 2
        Output: Foundation color info
        """
        category = user_profile['general_classification']['category']
        undertone = user_profile['general_classification']['undertone']
        skin_hex = user_profile['exact_skin_color']['hex']
        
        # Foundation recommendation
        foundation_rec = {
            'your_skin_color': skin_hex,
            'recommended_shade': skin_hex,  # Exact match
            'shade_description': self._get_shade_description(category, undertone),
            'undertone_note': self._get_undertone_note(undertone),
            'shopping_tip': self._get_shopping_tip(category, undertone)
        }
        
        return foundation_rec
    
    def _get_shade_description(self, category, undertone):
        """Generate foundation shade description"""
        descriptions = {
            'Very Fair': {
                'Warm': 'Light beige with golden undertones',
                'Cool': 'Porcelain with pink undertones',
                'Neutral': 'Light ivory with balanced tones'
            },
            'Fair': {
                'Warm': 'Light to medium beige with warm golden tones',
                'Cool': 'Light with pink or rosy undertones',
                'Neutral': 'Light beige with neutral balance'
            },
            'Intermediate': {
                'Warm': 'Medium beige with golden or peachy tones',
                'Cool': 'Medium with rose or pink undertones',
                'Neutral': 'True beige with neutral undertones'
            },
            'Tan': {
                'Warm': 'Medium to tan with warm golden tones',
                'Cool': 'Tan with cool red undertones',
                'Neutral': 'Tan with balanced undertones'
            },
            'Brown': {
                'Warm': 'Rich brown with warm golden undertones',
                'Cool': 'Brown with cool red or berry undertones',
                'Neutral': 'Deep brown with neutral undertones'
            },
            'Dark': {
                'Warm': 'Deep brown with warm golden undertones',
                'Cool': 'Deep with cool red undertones',
                'Neutral': 'Rich ebony with neutral balance'
            }
        }
        
        return descriptions.get(category, {}).get(undertone, 'Balanced undertones')
    
    def _get_undertone_note(self, undertone):
        """Foundation undertone guidance"""
        notes = {
            'Warm': 'Look for foundations labeled: Warm, Golden, Yellow, Peachy',
            'Cool': 'Look for foundations labeled: Cool, Pink, Rosy, Red',
            'Neutral': 'Look for foundations labeled: Neutral, Beige, Natural'
        }
        return notes.get(undertone, 'Balanced undertones')
    
    def _get_shopping_tip(self, category, undertone):
        """Shopping tips"""
        return f"When shopping, ask for {category} shades with {undertone} undertones. Test on your jawline in natural light."
    
    # ============================================
    # LIPSTICK COLOR RECOMMENDATIONS
    # ============================================
    
    def recommend_lipstick_colors(self, user_profile):
        """
        Recommend lipstick colors (no brands)
        
        Input: user_profile from Member 2
        Output: List of suitable lipstick colors
        """
        undertone = user_profile['general_classification']['undertone']
        category = user_profile['general_classification']['category']
        
        # Get color recommendations based on undertone
        colors = self._get_lipstick_colors_by_undertone(undertone, category)
        
        return {
            'best_colors': colors['best'],
            'good_colors': colors['good'],
            'avoid_colors': colors['avoid'],
            'nude_recommendation': colors['nude'],
            'bold_recommendation': colors['bold']
        }
    
    def _get_lipstick_colors_by_undertone(self, undertone, category):
        """
        Define lipstick color recommendations based on undertone
        Using color theory principles
        """
        
        if undertone == 'Warm':
            return {
                'best': [
                    {'color_name': 'Coral', 'hex': '#FF6F61', 'description': 'Peachy coral - perfect for everyday'},
                    {'color_name': 'Warm Nude', 'hex': '#D4A184', 'description': 'Warm beige nude - natural look'},
                    {'color_name': 'Terracotta', 'hex': '#C4795B', 'description': 'Earthy terracotta - sophisticated'},
                    {'color_name': 'Brick Red', 'hex': '#CB4154', 'description': 'Warm brick red - bold choice'},
                    {'color_name': 'Peach', 'hex': '#FFAB91', 'description': 'Soft peach - fresh and youthful'}
                ],
                'good': [
                    {'color_name': 'Orange Red', 'hex': '#FF5733', 'description': 'Warm orange-red'},
                    {'color_name': 'Copper', 'hex': '#B87333', 'description': 'Metallic copper'},
                    {'color_name': 'Caramel', 'hex': '#C68E6E', 'description': 'Rich caramel brown'},
                    {'color_name': 'Tangerine', 'hex': '#FF9966', 'description': 'Bright tangerine'},
                    {'color_name': 'Warm Pink', 'hex': '#FF9999', 'description': 'Peachy pink'}
                ],
                'avoid': [
                    {'color_name': 'Cool Purple', 'hex': '#8B7BA8', 'description': 'Can look washed out'},
                    {'color_name': 'Blue-Red', 'hex': '#DC143C', 'description': 'Too cool-toned'},
                    {'color_name': 'Hot Pink', 'hex': '#FF1493', 'description': 'Can clash with warm tones'}
                ],
                'nude': {'color_name': 'Warm Nude', 'hex': '#D4A184', 'description': 'Your perfect nude - warm beige'},
                'bold': {'color_name': 'Brick Red', 'hex': '#CB4154', 'description': 'Your perfect bold - warm red'}
            }
        
        elif undertone == 'Cool':
            return {
                'best': [
                    {'color_name': 'Berry', 'hex': '#8B3A62', 'description': 'Deep berry - elegant and rich'},
                    {'color_name': 'Mauve', 'hex': '#B784A7', 'description': 'Soft mauve - sophisticated'},
                    {'color_name': 'Rose Pink', 'hex': '#FF66B2', 'description': 'Cool rose pink - feminine'},
                    {'color_name': 'Blue Red', 'hex': '#DC143C', 'description': 'True blue-based red - classic'},
                    {'color_name': 'Plum', 'hex': '#8E4585', 'description': 'Rich plum - dramatic'}
                ],
                'good': [
                    {'color_name': 'Cool Nude', 'hex': '#D8BFD8', 'description': 'Rosy nude'},
                    {'color_name': 'Raspberry', 'hex': '#E30B5C', 'description': 'Bright raspberry'},
                    {'color_name': 'Wine', 'hex': '#722F37', 'description': 'Deep wine'},
                    {'color_name': 'Fuchsia', 'hex': '#FF00FF', 'description': 'Bold fuchsia'},
                    {'color_name': 'Cool Pink', 'hex': '#FFB6C1', 'description': 'Soft cool pink'}
                ],
                'avoid': [
                    {'color_name': 'Orange', 'hex': '#FF8C00', 'description': 'Can look too warm'},
                    {'color_name': 'Coral', 'hex': '#FF6F61', 'description': 'Too warm-toned'},
                    {'color_name': 'Yellow-based Nude', 'hex': '#D2B48C', 'description': 'Can look muddy'}
                ],
                'nude': {'color_name': 'Cool Nude', 'hex': '#D8BFD8', 'description': 'Your perfect nude - rosy beige'},
                'bold': {'color_name': 'Blue Red', 'hex': '#DC143C', 'description': 'Your perfect bold - true red'}
            }
        
        else:  # Neutral
            return {
                'best': [
                    {'color_name': 'Rose', 'hex': '#FF007F', 'description': 'Balanced rose - versatile'},
                    {'color_name': 'Nude Pink', 'hex': '#E8B4B8', 'description': 'True nude pink - natural'},
                    {'color_name': 'Soft Red', 'hex': '#E74C3C', 'description': 'Neutral red - universally flattering'},
                    {'color_name': 'Dusty Rose', 'hex': '#DCAE96', 'description': 'Muted rose - elegant'},
                    {'color_name': 'Neutral Berry', 'hex': '#A8516E', 'description': 'Balanced berry - sophisticated'}
                ],
                'good': [
                    {'color_name': 'Neutral Nude', 'hex': '#C9A79C', 'description': 'True neutral nude'},
                    {'color_name': 'Warm Pink', 'hex': '#FF9999', 'description': 'Slightly warm pink'},
                    {'color_name': 'Cool Pink', 'hex': '#FFB6C1', 'description': 'Slightly cool pink'},
                    {'color_name': 'Balanced Red', 'hex': '#E63946', 'description': 'True neutral red'},
                    {'color_name': 'Terracotta Rose', 'hex': '#C97C64', 'description': 'Balanced earthy rose'}
                ],
                'avoid': [
                    {'color_name': 'Extreme Orange', 'hex': '#FF6600', 'description': 'Too warm'},
                    {'color_name': 'Extreme Purple', 'hex': '#9370DB', 'description': 'Too cool'}
                ],
                'nude': {'color_name': 'Nude Pink', 'hex': '#E8B4B8', 'description': 'Your perfect nude - balanced pink'},
                'bold': {'color_name': 'Soft Red', 'hex': '#E74C3C', 'description': 'Your perfect bold - true red'}
            }
    
    # ============================================
    # COMPLETE RECOMMENDATION
    # ============================================
    
    def get_all_recommendations(self, user_profile):
        """
        Get all color recommendations for a user
        
        Input: user_profile from Member 2
        Output: Complete color recommendations
        """
        foundation = self.recommend_foundation_color(user_profile)
        lipstick = self.recommend_lipstick_colors(user_profile)
        
        return {
            'user_info': {
                'skin_tone': user_profile['general_classification']['category'],
                'undertone': user_profile['general_classification']['undertone'],
                'detailed_classification': user_profile['detailed_classification']
            },
            'foundation_recommendation': foundation,
            'lipstick_recommendations': lipstick
        }
    
    def print_recommendations(self, recommendations):
        """Print formatted recommendations"""
        print("\n" + "="*80)
        print("                    COLOR RECOMMENDATIONS - PINK AURA")
        print("="*80)
        
        # User Info
        print(f"\n👤 YOUR SKIN PROFILE:")
        print(f"   Skin Tone: {recommendations['user_info']['skin_tone']}")
        print(f"   Undertone: {recommendations['user_info']['undertone']}")
        print(f"   Classification: {recommendations['user_info']['detailed_classification']}")
        
        # Foundation
        print(f"\n💄 FOUNDATION RECOMMENDATION:")
        foundation = recommendations['foundation_recommendation']
        print(f"   Your Skin Color: {foundation['your_skin_color']}")
        print(f"   Description: {foundation['shade_description']}")
        print(f"   What to Look For: {foundation['undertone_note']}")
        print(f"   💡 Tip: {foundation['shopping_tip']}")
        
        # Lipstick - Best Colors
        print(f"\n💋 BEST LIPSTICK COLORS FOR YOU:")
        lipstick = recommendations['lipstick_recommendations']
        for i, color in enumerate(lipstick['best_colors'], 1):
            print(f"   {i}. {color['color_name']} ({color['hex']})")
            print(f"      → {color['description']}")
        
        # Perfect Nude and Bold
        print(f"\n✨ YOUR SIGNATURE SHADES:")
        print(f"   Perfect Nude: {lipstick['nude_recommendation']['color_name']} ({lipstick['nude_recommendation']['hex']})")
        print(f"   → {lipstick['nude_recommendation']['description']}")
        print(f"   Perfect Bold: {lipstick['bold_recommendation']['color_name']} ({lipstick['bold_recommendation']['hex']})")
        print(f"   → {lipstick['bold_recommendation']['description']}")
        
        # Good Options
        print(f"\n👍 MORE GREAT OPTIONS:")
        for color in lipstick['good_colors']:
            print(f"   • {color['color_name']} ({color['hex']}) - {color['description']}")
        
        # Colors to Avoid
        print(f"\n⚠️  COLORS TO AVOID:")
        for color in lipstick['avoid_colors']:
            print(f"   ✗ {color['color_name']} ({color['hex']}) - {color['description']}")
        
        print("="*80 + "\n")


# =============================
# Keep original main behavior
# (do not change previous logic)
# =============================
if __name__ == "__main__":
    # --- original recommend_from_skin test (kept unchanged) ---
    sample = {"skin_lab": "76.5,1.8,15.2", "skin_tone": "fair", "undertone": "neutral"}
    recs = recommend_from_skin(sample)
    print("Foundations:")
    for f in recs.get("foundations", []):
        print(f)
    print("\nLipsticks:")
    for l in recs.get("lipsticks", []):
        print(l)

    # --- added: run class-based test (from your provided snippet) ---
    # This section only demonstrates the class-based output and does not modify any existing logic.
    print("\n\n🎨 Testing Color Recommender (class-based) 🎨\n")
    test_profile_warm = {
        'general_classification': {
            'category': 'Fair',
            'fitzpatrick': 'II',
            'undertone': 'Warm',
            'undertone_confidence': 0.67
        },
        'exact_skin_color': {
            'L': 84.234,
            'a': 5.671,
            'b': 18.923,
            'hex': '#ebcdb4'
        },
        'detailed_classification': 'Light-Warm'
    }

    recommender = ColorRecommender()
    recommendations = recommender.get_all_recommendations(test_profile_warm)
    recommender.print_recommendations(recommendations)

    print("\n" + "="*80)
    print("Testing Complete!")
    print("="*80 + "\n")
