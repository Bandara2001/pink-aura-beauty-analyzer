"""
Pink Aura - Dress Palette Generator
Member 4 - Dress Color Recommendations

Generates 5 harmonious dress colors based on skin tone analysis.
No image processing - pure color theory based on skin tone!
"""

import numpy as np
import colorsys
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from typing import List, Dict
import os

class DressPaletteGenerator:
    """
    Generates dress color palettes based on skin tone
    Uses color theory and seasonal color analysis principles
    """
    
    def __init__(self):
        print("✅ Dress Palette Generator initialized!")
        
        # Define color palettes for each undertone
        self.warm_undertone_palette = self._define_warm_palette()
        self.cool_undertone_palette = self._define_cool_palette()
        self.neutral_undertone_palette = self._define_neutral_palette()
    
    # ============================================
    # COLOR PALETTE DEFINITIONS
    # ============================================
    
    def _define_warm_palette(self) -> Dict:
        """
        Define dress color palettes for WARM undertones
        Based on color theory: warm undertones suit earthy, golden, warm colors
        """
        return {
            'Very Fair': [
                {'name': 'Peach', 'hex': '#FFDAB9', 'rgb': [255, 218, 185], 'description': 'Soft peachy tones complement fair warm skin'},
                {'name': 'Coral', 'hex': '#FF7F50', 'rgb': [255, 127, 80], 'description': 'Vibrant coral adds warmth and glow'},
                {'name': 'Sage Green', 'hex': '#9DC183', 'rgb': [157, 193, 131], 'description': 'Soft sage creates elegant contrast'},
                {'name': 'Warm Beige', 'hex': '#D4A574', 'rgb': [212, 165, 116], 'description': 'Neutral beige for sophisticated look'},
                {'name': 'Golden Yellow', 'hex': '#F4C542', 'rgb': [244, 197, 66], 'description': 'Golden yellow enhances warm glow'}
            ],
            'Fair': [
                {'name': 'Terracotta', 'hex': '#E07856', 'rgb': [224, 120, 86], 'description': 'Earthy terracotta complements warmth'},
                {'name': 'Olive Green', 'hex': '#6B8E23', 'rgb': [107, 142, 35], 'description': 'Rich olive creates depth'},
                {'name': 'Burnt Orange', 'hex': '#CC5500', 'rgb': [204, 85, 0], 'description': 'Bold burnt orange makes statement'},
                {'name': 'Camel', 'hex': '#C19A6B', 'rgb': [193, 154, 107], 'description': 'Classic camel for timeless elegance'},
                {'name': 'Warm Coral', 'hex': '#FF6F61', 'rgb': [255, 111, 97], 'description': 'Warm coral adds vibrancy'}
            ],
            'Intermediate': [
                {'name': 'Rust', 'hex': '#B7410E', 'rgb': [183, 65, 14], 'description': 'Deep rust complements medium tones'},
                {'name': 'Mustard Yellow', 'hex': '#FFDB58', 'rgb': [255, 219, 88], 'description': 'Bold mustard creates pop of color'},
                {'name': 'Forest Green', 'hex': '#228B22', 'rgb': [34, 139, 34], 'description': 'Rich forest green adds depth'},
                {'name': 'Bronze', 'hex': '#CD7F32', 'rgb': [205, 127, 50], 'description': 'Metallic bronze enhances warmth'},
                {'name': 'Warm Brown', 'hex': '#8B4513', 'rgb': [139, 69, 19], 'description': 'Earthy brown for grounded look'}
            ],
            'Tan': [
                {'name': 'Burnt Sienna', 'hex': '#E97451', 'rgb': [233, 116, 81], 'description': 'Warm burnt sienna complements tan skin'},
                {'name': 'Golden Rod', 'hex': '#DAA520', 'rgb': [218, 165, 32], 'description': 'Rich golden rod enhances warmth'},
                {'name': 'Deep Olive', 'hex': '#556B2F', 'rgb': [85, 107, 47], 'description': 'Deep olive creates elegant contrast'},
                {'name': 'Copper', 'hex': '#B87333', 'rgb': [184, 115, 51], 'description': 'Metallic copper adds richness'},
                {'name': 'Warm Red', 'hex': '#DC143C', 'rgb': [220, 20, 60], 'description': 'Bold warm red makes statement'}
            ],
            'Brown': [
                {'name': 'Rich Amber', 'hex': '#FFBF00', 'rgb': [255, 191, 0], 'description': 'Rich amber enhances depth'},
                {'name': 'Deep Coral', 'hex': '#FF4040', 'rgb': [255, 64, 64], 'description': 'Deep coral adds vibrant warmth'},
                {'name': 'Hunter Green', 'hex': '#355E3B', 'rgb': [53, 94, 59], 'description': 'Deep hunter green creates contrast'},
                {'name': 'Chocolate Brown', 'hex': '#7B3F00', 'rgb': [123, 63, 0], 'description': 'Rich chocolate for sophisticated look'},
                {'name': 'Burnt Orange', 'hex': '#CC5500', 'rgb': [204, 85, 0], 'description': 'Bold burnt orange stands out'}
            ],
            'Dark': [
                {'name': 'Gold', 'hex': '#FFD700', 'rgb': [255, 215, 0], 'description': 'Vibrant gold illuminates deep skin'},
                {'name': 'Tangerine', 'hex': '#F28500', 'rgb': [242, 133, 0], 'description': 'Bright tangerine creates stunning contrast'},
                {'name': 'Emerald Green', 'hex': '#50C878', 'rgb': [80, 200, 120], 'description': 'Rich emerald adds luxury'},
                {'name': 'Warm Burgundy', 'hex': '#800020', 'rgb': [128, 0, 32], 'description': 'Deep burgundy for elegance'},
                {'name': 'Sunset Orange', 'hex': '#FD5E53', 'rgb': [253, 94, 83], 'description': 'Vibrant sunset orange pops beautifully'}
            ]
        }
    
    def _define_cool_palette(self) -> Dict:
        """
        Define dress color palettes for COOL undertones
        Based on color theory: cool undertones suit jewel tones, blues, purples
        """
        return {
            'Very Fair': [
                {'name': 'Soft Pink', 'hex': '#FFB6C1', 'rgb': [255, 182, 193], 'description': 'Delicate pink complements fair cool skin'},
                {'name': 'Lavender', 'hex': '#E6E6FA', 'rgb': [230, 230, 250], 'description': 'Soft lavender adds gentle color'},
                {'name': 'Powder Blue', 'hex': '#B0E0E6', 'rgb': [176, 224, 230], 'description': 'Light blue creates fresh look'},
                {'name': 'Silver Gray', 'hex': '#C0C0C0', 'rgb': [192, 192, 192], 'description': 'Elegant silver for sophistication'},
                {'name': 'Cool Mint', 'hex': '#98FF98', 'rgb': [152, 255, 152], 'description': 'Fresh mint adds brightness'}
            ],
            'Fair': [
                {'name': 'Rose Pink', 'hex': '#FF66B2', 'rgb': [255, 102, 178], 'description': 'Vibrant rose complements cool tones'},
                {'name': 'Periwinkle', 'hex': '#CCCCFF', 'rgb': [204, 204, 255], 'description': 'Soft periwinkle adds charm'},
                {'name': 'Mint Green', 'hex': '#3EB489', 'rgb': [62, 180, 137], 'description': 'Cool mint creates freshness'},
                {'name': 'Slate Blue', 'hex': '#6A5ACD', 'rgb': [106, 90, 205], 'description': 'Rich slate blue adds depth'},
                {'name': 'Cool Gray', 'hex': '#708090', 'rgb': [112, 128, 144], 'description': 'Sophisticated gray for elegance'}
            ],
            'Intermediate': [
                {'name': 'Fuchsia', 'hex': '#FF00FF', 'rgb': [255, 0, 255], 'description': 'Bold fuchsia makes statement'},
                {'name': 'Royal Blue', 'hex': '#4169E1', 'rgb': [65, 105, 225], 'description': 'Classic royal blue for sophistication'},
                {'name': 'Emerald', 'hex': '#50C878', 'rgb': [80, 200, 120], 'description': 'Rich emerald adds luxury'},
                {'name': 'Plum', 'hex': '#8E4585', 'rgb': [142, 69, 133], 'description': 'Deep plum creates elegance'},
                {'name': 'Teal', 'hex': '#008080', 'rgb': [0, 128, 128], 'description': 'Cool teal for modern look'}
            ],
            'Tan': [
                {'name': 'Magenta', 'hex': '#FF00FF', 'rgb': [255, 0, 255], 'description': 'Vibrant magenta pops beautifully'},
                {'name': 'Sapphire Blue', 'hex': '#0F52BA', 'rgb': [15, 82, 186], 'description': 'Deep sapphire adds richness'},
                {'name': 'Jade Green', 'hex': '#00A86B', 'rgb': [0, 168, 107], 'description': 'Rich jade creates contrast'},
                {'name': 'Wine', 'hex': '#722F37', 'rgb': [114, 47, 55], 'description': 'Deep wine for sophistication'},
                {'name': 'Cool Red', 'hex': '#DC143C', 'rgb': [220, 20, 60], 'description': 'True red with blue undertones'}
            ],
            'Brown': [
                {'name': 'Hot Pink', 'hex': '#FF69B4', 'rgb': [255, 105, 180], 'description': 'Vibrant hot pink creates drama'},
                {'name': 'Cobalt Blue', 'hex': '#0047AB', 'rgb': [0, 71, 171], 'description': 'Rich cobalt adds depth'},
                {'name': 'Purple', 'hex': '#800080', 'rgb': [128, 0, 128], 'description': 'Royal purple for elegance'},
                {'name': 'Turquoise', 'hex': '#40E0D0', 'rgb': [64, 224, 208], 'description': 'Bright turquoise pops beautifully'},
                {'name': 'Crimson', 'hex': '#DC143C', 'rgb': [220, 20, 60], 'description': 'Deep crimson makes statement'}
            ],
            'Dark': [
                {'name': 'Electric Pink', 'hex': '#FF1493', 'rgb': [255, 20, 147], 'description': 'Bold electric pink illuminates'},
                {'name': 'Bright Blue', 'hex': '#0066FF', 'rgb': [0, 102, 255], 'description': 'Vibrant blue creates stunning contrast'},
                {'name': 'Violet', 'hex': '#8A2BE2', 'rgb': [138, 43, 226], 'description': 'Rich violet adds luxury'},
                {'name': 'Aqua', 'hex': '#00FFFF', 'rgb': [0, 255, 255], 'description': 'Bright aqua pops dramatically'},
                {'name': 'Magenta', 'hex': '#FF00FF', 'rgb': [255, 0, 255], 'description': 'Vibrant magenta for bold look'}
            ]
        }
    
    def _define_neutral_palette(self) -> Dict:
        """
        Define dress color palettes for NEUTRAL undertones
        Based on color theory: neutral undertones can wear both warm and cool
        """
        return {
            'Very Fair': [
                {'name': 'Blush Pink', 'hex': '#FFC0CB', 'rgb': [255, 192, 203], 'description': 'Soft blush suits neutral fair skin'},
                {'name': 'Sky Blue', 'hex': '#87CEEB', 'rgb': [135, 206, 235], 'description': 'Light sky blue for freshness'},
                {'name': 'Soft Peach', 'hex': '#FFE5B4', 'rgb': [255, 229, 180], 'description': 'Gentle peach adds warmth'},
                {'name': 'Ivory', 'hex': '#FFFFF0', 'rgb': [255, 255, 240], 'description': 'Classic ivory for elegance'},
                {'name': 'Soft Lilac', 'hex': '#DDA0DD', 'rgb': [221, 160, 221], 'description': 'Delicate lilac adds charm'}
            ],
            'Fair': [
                {'name': 'Rose', 'hex': '#FF007F', 'rgb': [255, 0, 127], 'description': 'Balanced rose complements neutral tones'},
                {'name': 'Aqua Blue', 'hex': '#00CED1', 'rgb': [0, 206, 209], 'description': 'Fresh aqua blue adds brightness'},
                {'name': 'Dusty Rose', 'hex': '#DCAE96', 'rgb': [220, 174, 150], 'description': 'Muted rose for sophistication'},
                {'name': 'Taupe', 'hex': '#483C32', 'rgb': [72, 60, 50], 'description': 'Neutral taupe for versatility'},
                {'name': 'Soft Coral', 'hex': '#F88379', 'rgb': [248, 131, 121], 'description': 'Gentle coral adds warmth'}
            ],
            'Intermediate': [
                {'name': 'True Red', 'hex': '#FF0000', 'rgb': [255, 0, 0], 'description': 'Classic red for universal appeal'},
                {'name': 'Teal Blue', 'hex': '#008080', 'rgb': [0, 128, 128], 'description': 'Balanced teal adds depth'},
                {'name': 'Mauve', 'hex': '#E0B0FF', 'rgb': [224, 176, 255], 'description': 'Soft mauve for elegance'},
                {'name': 'Khaki', 'hex': '#C3B091', 'rgb': [195, 176, 145], 'description': 'Neutral khaki for versatility'},
                {'name': 'Salmon', 'hex': '#FA8072', 'rgb': [250, 128, 114], 'description': 'Warm salmon adds glow'}
            ],
            'Tan': [
                {'name': 'Burgundy', 'hex': '#800020', 'rgb': [128, 0, 32], 'description': 'Deep burgundy for sophistication'},
                {'name': 'Navy Blue', 'hex': '#000080', 'rgb': [0, 0, 128], 'description': 'Classic navy for elegance'},
                {'name': 'Olive', 'hex': '#808000', 'rgb': [128, 128, 0], 'description': 'Balanced olive adds depth'},
                {'name': 'Rust Red', 'hex': '#B7410E', 'rgb': [183, 65, 14], 'description': 'Warm rust for richness'},
                {'name': 'Forest', 'hex': '#228B22', 'rgb': [34, 139, 34], 'description': 'Deep forest green adds contrast'}
            ],
            'Brown': [
                {'name': 'Deep Red', 'hex': '#8B0000', 'rgb': [139, 0, 0], 'description': 'Rich deep red adds drama'},
                {'name': 'Royal Purple', 'hex': '#7851A9', 'rgb': [120, 81, 169], 'description': 'Regal purple for elegance'},
                {'name': 'Teal Green', 'hex': '#008B8B', 'rgb': [0, 139, 139], 'description': 'Deep teal creates richness'},
                {'name': 'Warm Gray', 'hex': '#808080', 'rgb': [128, 128, 128], 'description': 'Sophisticated gray for balance'},
                {'name': 'Terracotta', 'hex': '#E2725B', 'rgb': [226, 114, 91], 'description': 'Earthy terracotta adds warmth'}
            ],
            'Dark': [
                {'name': 'Bright Red', 'hex': '#FF0000', 'rgb': [255, 0, 0], 'description': 'Vivid red creates stunning impact'},
                {'name': 'Electric Blue', 'hex': '#7DF9FF', 'rgb': [125, 249, 255], 'description': 'Bright blue illuminates beautifully'},
                {'name': 'Vibrant Purple', 'hex': '#9400D3', 'rgb': [148, 0, 211], 'description': 'Bold purple adds luxury'},
                {'name': 'Bright Turquoise', 'hex': '#00CED1', 'rgb': [0, 206, 209], 'description': 'Vivid turquoise pops dramatically'},
                {'name': 'Coral Red', 'hex': '#FF4040', 'rgb': [255, 64, 64], 'description': 'Bright coral for vibrant look'}
            ]
        }
    
    # ============================================
    # MAIN FUNCTION: GENERATE DRESS PALETTE
    # ============================================
    
    def generate_dress_palette(self, user_profile: Dict) -> Dict:
        """
        Generate 5 dress colors based on user's skin tone profile
        
        Args:
            user_profile: Skin tone profile from Member 2
            
        Returns:
            Dictionary with 5 recommended dress colors
        """
        category = user_profile['general_classification']['category']
        undertone = user_profile['general_classification']['undertone']
        
        print(f"\n🎨 Generating dress palette for:")
        print(f"   Skin Tone: {category}")
        print(f"   Undertone: {undertone}")
        
        # Select appropriate palette
        if undertone == 'Warm':
            palette_source = self.warm_undertone_palette
        elif undertone == 'Cool':
            palette_source = self.cool_undertone_palette
        else:
            palette_source = self.neutral_undertone_palette
        
        # Get colors for this skin tone category
        dress_colors = palette_source.get(category, palette_source['Intermediate'])
        
        print(f"✅ Generated {len(dress_colors)} dress colors!")
        
        return {
            'user_info': {
                'skin_tone': category,
                'undertone': undertone,
                'detailed_classification': user_profile['detailed_classification']
            },
            'dress_colors': dress_colors,
            'styling_tips': self._get_styling_tips(undertone, category)
        }
    
    def _get_styling_tips(self, undertone: str, category: str) -> Dict:
        """Generate styling tips based on undertone"""
        tips = {
            'Warm': {
                'best_colors': 'Earth tones, warm reds, oranges, yellows, olive greens',
                'avoid_colors': 'Icy pastels, cool blues, pure black',
                'metals': 'Gold, bronze, copper jewelry',
                'patterns': 'Warm prints, autumn-inspired patterns',
                'tip': 'Warm undertones glow in earthy, golden colors!'
            },
            'Cool': {
                'best_colors': 'Jewel tones, blues, purples, pinks, emerald greens',
                'avoid_colors': 'Orange, warm yellows, earth tones',
                'metals': 'Silver, platinum, white gold jewelry',
                'patterns': 'Cool prints, winter-inspired patterns',
                'tip': 'Cool undertones shine in jewel tones and blues!'
            },
            'Neutral': {
                'best_colors': 'Most colors! Both warm and cool tones work',
                'avoid_colors': 'Very few - you are versatile!',
                'metals': 'Both gold and silver jewelry',
                'patterns': 'Any patterns work beautifully',
                'tip': 'Lucky you! Neutral undertones can wear almost any color!'
            }
        }
        
        return tips.get(undertone, tips['Neutral'])
    
    # ============================================
    # VISUALIZATION
    # ============================================
    
    def visualize_dress_palette(self, palette_result: Dict, save_path: str = None):
        """
        Create visual representation of dress color palette
        
        Args:
            palette_result: Result from generate_dress_palette()
            save_path: Optional path to save visualization
        """
        print("\n🎨 Creating dress palette visualization...")
        
        fig = plt.figure(figsize=(14, 10))
        gs = fig.add_gridspec(3, 3, hspace=0.4, wspace=0.3)
        
        user_info = palette_result['user_info']
        dress_colors = palette_result['dress_colors']
        styling_tips = palette_result['styling_tips']
        
        fig.suptitle(f'Dress Color Palette - {user_info["detailed_classification"]}', 
                     fontsize=18, fontweight='bold')
        
        # Title section
        ax_title = fig.add_subplot(gs[0, :])
        ax_title.text(0.5, 0.7, f"Your Perfect Dress Colors", 
                     ha='center', va='center', fontsize=20, fontweight='bold')
        ax_title.text(0.5, 0.3, f"Skin Tone: {user_info['skin_tone']} | Undertone: {user_info['undertone']}", 
                     ha='center', va='center', fontsize=14, style='italic')
        ax_title.axis('off')
        
        # Display 5 dress colors
        for i, color in enumerate(dress_colors):
            row = 1 + (i // 3)
            col = i % 3
            
            ax = fig.add_subplot(gs[row, col])
            
            # Create color swatch
            color_patch = Rectangle((0, 0), 1, 1, 
                                   facecolor=color['hex'], 
                                   edgecolor='black', 
                                   linewidth=2)
            ax.add_patch(color_patch)
            
            # Add color info
            ax.text(0.5, -0.15, color['name'], 
                   ha='center', va='top', fontsize=14, fontweight='bold')
            ax.text(0.5, -0.25, color['hex'], 
                   ha='center', va='top', fontsize=10, family='monospace')
            ax.text(0.5, -0.45, color['description'], 
                   ha='center', va='top', fontsize=8, 
                   wrap=True, style='italic')
            
            ax.set_xlim(0, 1)
            ax.set_ylim(-0.6, 1)
            ax.axis('off')
        
        plt.tight_layout()
        
        if save_path:
            os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Visualization saved to: {save_path}")
        
        plt.show()
        print("✅ Visualization displayed!")
    
    def print_dress_palette(self, palette_result: Dict):
        """Print formatted dress palette recommendations"""
        print("\n" + "="*80)
        print("                    DRESS COLOR PALETTE - PINK AURA")
        print("="*80)
        
        user_info = palette_result['user_info']
        dress_colors = palette_result['dress_colors']
        styling_tips = palette_result['styling_tips']
        
        print(f"\n👤 YOUR PROFILE:")
        print(f"   Skin Tone: {user_info['skin_tone']}")
        print(f"   Undertone: {user_info['undertone']}")
        print(f"   Classification: {user_info['detailed_classification']}")
        
        print(f"\n👗 YOUR 5 PERFECT DRESS COLORS:")
        for i, color in enumerate(dress_colors, 1):
            print(f"\n   {i}. {color['name']} ({color['hex']})")
            print(f"      RGB: ({color['rgb'][0]}, {color['rgb'][1]}, {color['rgb'][2]})")
            print(f"      💡 {color['description']}")
        
        print(f"\n✨ STYLING TIPS:")
        print(f"   Best Colors: {styling_tips['best_colors']}")
        print(f"   Avoid: {styling_tips['avoid_colors']}")
        print(f"   Jewelry: {styling_tips['metals']}")
        print(f"   Patterns: {styling_tips['patterns']}")
        print(f"   💬 {styling_tips['tip']}")
        
        print("="*80 + "\n")


# Test function
if __name__ == "__main__":
    print("\n🎨 Testing Dress Palette Generator 🎨\n")
    
    # Simulated user profile from Member 2
    test_profile = {
        'general_classification': {
            'category': 'Fair',
            'undertone': 'Warm',
            'undertone_confidence': 0.67
        },
        'detailed_classification': 'Light-Warm'
    }
    
    # Generate palette
    generator = DressPaletteGenerator()
    palette = generator.generate_dress_palette(test_profile)
    
    # Print results
    generator.print_dress_palette(palette)
    
    # Visualize
    generator.visualize_dress_palette(palette, 'results/dress_palette_test.png')
    
    print("\n✅ Test complete!")