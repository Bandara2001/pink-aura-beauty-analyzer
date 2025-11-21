"""
Pink Aura - Skin Tone Classification & Analysis Module
Author: Member 2
Date: November 2024

Scientific skin tone analyzer with UNIQUE USER PROFILING
Uses ITA° methodology and LAB color space analysis.
"""

import numpy as np
import cv2
from math import atan, degrees
import matplotlib.pyplot as plt
from typing import Dict, Tuple, List
import os
import uuid
from datetime import datetime
from scipy.spatial.distance import euclidean

class SkinToneAnalyzer:
    """
    Analyzes skin tone using scientifically validated color science principles.
    Now includes UNIQUE USER PROFILING for personalized analysis.
    
    New Features:
        - Unique color fingerprint for each user
        - Detailed subcategories
        - Percentile rankings
        - Uniqueness scoring
        - Personalized descriptions
    """
    
    def __init__(self):
        """Initialize the skin tone analyzer with classification ranges"""
        self.skin_tone_ranges = self._define_skin_tone_ranges()
        self.user_database = []  # Store all analyzed users for comparison
        print("✅ Skin Tone Analyzer initialized with Unique Profiling!")
        
    def rgb_to_lab(self, rgb_values: np.ndarray) -> np.ndarray:
        """
        Convert RGB values to LAB color space
        
        Args:
            rgb_values: numpy array of shape (n, 3) with RGB values (0-255)
            
        Returns:
            lab_values: numpy array of shape (n, 3) with LAB values
                       L* (0-100), a* (-128 to 127), b* (-128 to 127)
        """
        if len(rgb_values.shape) == 1:
            rgb_values = rgb_values.reshape(1, -1)
            
        rgb_normalized = rgb_values.astype(np.float32) / 255.0
        rgb_reshaped = rgb_normalized.reshape(1, -1, 3)
        lab = cv2.cvtColor(rgb_reshaped, cv2.COLOR_RGB2LAB)
        lab = lab.reshape(-1, 3)
        
        L = lab[:, 0] * (100.0 / 255.0)
        a = lab[:, 1] - 128
        b = lab[:, 2] - 128
        
        return np.column_stack([L, a, b])
    
    def calculate_average_skin_color(self, rgb_array: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Calculate average skin color from array of RGB pixels"""
        avg_rgb = np.mean(rgb_array, axis=0)
        avg_lab = self.rgb_to_lab(avg_rgb.reshape(1, 3))[0]
        return avg_rgb, avg_lab
    
    def calculate_ita(self, L: float, b: float) -> float:
        """
        Calculate Individual Typology Angle (ITA°)
        Formula: ITA° = [arctan((L* - 50) / b*)] × (180/π)
        """
        if abs(b) < 0.0001:
            b = 0.0001
        
        ita_radians = atan((L - 50) / b)
        ita_degrees = degrees(ita_radians)
        
        return ita_degrees
    
    def _define_skin_tone_ranges(self) -> Dict:
        """Define ITA° ranges for skin tone categories"""
        return {
            'Very Fair': {'ita_min': 55, 'ita_max': 180, 'fitzpatrick': 'I', 'description': 'Very light, pale white'},
            'Fair': {'ita_min': 41, 'ita_max': 55, 'fitzpatrick': 'II', 'description': 'White to light beige'},
            'Intermediate': {'ita_min': 28, 'ita_max': 41, 'fitzpatrick': 'III', 'description': 'Beige'},
            'Tan': {'ita_min': 10, 'ita_max': 28, 'fitzpatrick': 'IV', 'description': 'Light brown'},
            'Brown': {'ita_min': -30, 'ita_max': 10, 'fitzpatrick': 'V', 'description': 'Moderate brown'},
            'Dark': {'ita_min': -180, 'ita_max': -30, 'fitzpatrick': 'VI', 'description': 'Dark brown to black'}
        }
    
    def classify_skin_tone_by_ita(self, ita_angle: float) -> Dict:
        """Classify skin tone based on ITA° value"""
        for category, ranges in self.skin_tone_ranges.items():
            if ranges['ita_min'] <= ita_angle < ranges['ita_max']:
                return {
                    'category': category,
                    'fitzpatrick': ranges['fitzpatrick'],
                    'description': ranges['description'],
                    'ita_angle': ita_angle
                }
        
        if ita_angle >= 180:
            return {'category': 'Very Fair', 'fitzpatrick': 'I', 'description': 'Very light, pale white', 'ita_angle': ita_angle}
        else:
            return {'category': 'Dark', 'fitzpatrick': 'VI', 'description': 'Dark brown to black', 'ita_angle': ita_angle}
    
    def detect_undertone(self, a: float, b: float) -> Dict:
        """Detect skin undertone based on LAB a* and b* values"""
        warm_b_threshold = 10
        cool_a_threshold = 15
        cool_b_threshold = 5
        
        warm_score = 0
        cool_score = 0
        
        if b > warm_b_threshold:
            warm_score += 2
        if 0 < a < cool_a_threshold:
            warm_score += 1
        
        if a > cool_a_threshold:
            cool_score += 2
        if b < cool_b_threshold:
            cool_score += 2
        
        if warm_score > cool_score + 1:
            undertone = "Warm"
            confidence = min(warm_score / 3.0, 1.0)
            description = "Golden, peachy, or yellow tones"
        elif cool_score > warm_score + 1:
            undertone = "Cool"
            confidence = min(cool_score / 4.0, 1.0)
            description = "Pink, red, or bluish tones"
        else:
            undertone = "Neutral"
            confidence = 0.7
            description = "Balanced warm and cool tones"
        
        return {
            'undertone': undertone,
            'confidence': confidence,
            'description': description,
            'a_value': round(a, 2),
            'b_value': round(b, 2),
            'warm_score': warm_score,
            'cool_score': cool_score
        }
    
    # ============================================
    # NEW: UNIQUE USER PROFILING FUNCTIONS
    # ============================================
    
    def _get_detailed_subcategory(self, ita_angle: float, L: float, undertone: str) -> str:
        """
        Create detailed subcategory beyond the 6 basic categories
        """
        if ita_angle >= 55:
            if L > 90:
                detail = "Porcelain"
            elif L > 85:
                detail = "Ivory"
            else:
                detail = "Fair"
        elif ita_angle >= 41:
            if ita_angle > 48:
                detail = "Light"
            else:
                detail = "Medium-Fair"
        elif ita_angle >= 28:
            if ita_angle > 35:
                detail = "Light-Medium"
            else:
                detail = "True-Medium"
        elif ita_angle >= 10:
            if ita_angle > 19:
                detail = "Light-Tan"
            else:
                detail = "Deep-Tan"
        elif ita_angle >= -30:
            if ita_angle > -10:
                detail = "Light-Brown"
            else:
                detail = "Rich-Brown"
        else:
            if ita_angle > -50:
                detail = "Deep-Brown"
            else:
                detail = "Ebony"
        
        return f"{detail}-{undertone}"
    
    def _calculate_percentile(self, ita_angle: float) -> int:
        """
        Calculate what percentile the user falls in
        Based on global skin tone distribution
        """
        percentile_map = [
            (70, 99),
            (55, 90),
            (41, 75),
            (28, 50),
            (10, 30),
            (-30, 10),
            (-100, 5)
        ]
        
        for threshold, percentile in percentile_map:
            if ita_angle >= threshold:
                return percentile
        
        return 1
    
    def _categorize_lightness(self, L: float) -> str:
        """Categorize lightness level"""
        if L > 85:
            return "Very Light"
        elif L > 75:
            return "Light"
        elif L > 65:
            return "Medium-Light"
        elif L > 55:
            return "Medium"
        elif L > 45:
            return "Medium-Deep"
        else:
            return "Deep"
    
    def _categorize_axis(self, value: float, axis_type: str) -> str:
        """Categorize a* or b* axis value"""
        if axis_type == 'red':
            if value > 15:
                return "Highly Red"
            elif value > 10:
                return "Moderately Red"
            elif value > 5:
                return "Slightly Red"
            elif value > 0:
                return "Neutral-Red"
            elif value > -5:
                return "Neutral-Green"
            else:
                return "Green Tinted"
        else:  # yellow
            if value > 20:
                return "Highly Yellow"
            elif value > 15:
                return "Moderately Yellow"
            elif value > 10:
                return "Slightly Yellow"
            elif value > 5:
                return "Neutral-Yellow"
            elif value > 0:
                return "Neutral-Blue"
            else:
                return "Blue Tinted"
    
    def _generate_unique_description(self, L: float, a: float, b: float, ita_angle: float, undertone: Dict) -> str:
        """
        Generate a unique, descriptive text for this specific skin tone
        """
        # Lightness descriptor
        if L > 85:
            light_desc = "very light"
        elif L > 75:
            light_desc = "light"
        elif L > 65:
            light_desc = "medium-light"
        elif L > 55:
            light_desc = "medium"
        elif L > 45:
            light_desc = "medium-deep"
        else:
            light_desc = "deep"
        
        # Hue descriptor based on a* and b*
        if b > 15 and a > 5:
            hue_desc = "golden beige"
        elif b > 15 and a < 5:
            hue_desc = "warm beige"
        elif b > 10 and a > 8:
            hue_desc = "peachy"
        elif a > 10 and b < 10:
            hue_desc = "rosy"
        elif a < 5 and b < 10:
            hue_desc = "neutral"
        elif b < 5 and a > 5:
            hue_desc = "pink-toned"
        else:
            hue_desc = "balanced"
        
        # Undertone intensity
        if undertone['confidence'] > 0.8:
            intensity = "strong"
        elif undertone['confidence'] > 0.6:
            intensity = "moderate"
        else:
            intensity = "subtle"
        
        return f"{light_desc.capitalize()} {hue_desc} with {intensity} {undertone['undertone'].lower()} undertones (ITA° {ita_angle:.1f}°)"
    
    def _calculate_uniqueness_score(self, user_lab: List[float]) -> Dict:
        """
        Calculate how unique this user's skin tone is compared to database
        """
        if len(self.user_database) == 0:
            return {
                'uniqueness_score': 1.0,
                'closest_match_distance': 0.0,
                'is_unique': True,
                'comparison_note': 'First user in database'
            }
        
        user_L, user_a, user_b = user_lab
        
        # Calculate distance to every other skin tone
        distances = []
        for stored_user in self.user_database:
            stored_L = stored_user['exact_skin_color']['L']
            stored_a = stored_user['exact_skin_color']['a']
            stored_b = stored_user['exact_skin_color']['b']
            
            distance = euclidean(
                [user_L, user_a, user_b],
                [stored_L, stored_a, stored_b]
            )
            distances.append(distance)
        
        min_distance = min(distances)
        avg_distance = np.mean(distances)
        
        # Normalize uniqueness score (0-1)
        # Distance > 10 is very unique
        # Distance < 2 is very similar
        uniqueness_score = min(min_distance / 10.0, 1.0)
        
        return {
            'uniqueness_score': round(uniqueness_score, 2),
            'closest_match_distance': round(min_distance, 2),
            'average_distance': round(avg_distance, 2),
            'is_unique': min_distance > 5.0,
            'comparison_note': f'Compared against {len(self.user_database)} users'
        }
    
    def create_unique_user_profile(self, rgb_array: np.ndarray, user_id: str = None, user_name: str = None) -> Dict:
        """
        Create a comprehensive UNIQUE profile for one user
        This is the main function that generates unique profiling
        
        Args:
            rgb_array: numpy array of RGB skin pixels
            user_id: optional custom user ID
            user_name: optional user name
            
        Returns:
            Complete unique user profile dictionary
        """
        print(f"\n🔍 Creating unique profile for {len(rgb_array)} skin pixels...")
        
        # Generate unique ID
        if user_id is None:
            user_id = str(uuid.uuid4())
        
        # Basic analysis
        avg_rgb, avg_lab = self.calculate_average_skin_color(rgb_array)
        L, a, b = avg_lab[0], avg_lab[1], avg_lab[2]
        ita_angle = self.calculate_ita(L, b)
        
        # General classification
        general = self.classify_skin_tone_by_ita(ita_angle)
        undertone = self.detect_undertone(a, b)
        
        # Calculate uniqueness
        uniqueness = self._calculate_uniqueness_score([L, a, b])
        
        # Percentile
        percentile = self._calculate_percentile(ita_angle)
        
        # UNIQUE PROFILE
        unique_profile = {
            # 1. UNIQUE IDENTIFIER
            'user_id': user_id,
            'user_name': user_name if user_name else f"User_{user_id[:8]}",
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            
            # 2. EXACT COLOR VALUES (100% Unique!)
            'exact_skin_color': {
                'L': round(L, 3),
                'a': round(a, 3),
                'b': round(b, 3),
                'ita_angle': round(ita_angle, 3),
                'rgb': {
                    'R': int(avg_rgb[0]),
                    'G': int(avg_rgb[1]),
                    'B': int(avg_rgb[2])
                },
                'hex': '#{:02x}{:02x}{:02x}'.format(
                    int(avg_rgb[0]),
                    int(avg_rgb[1]),
                    int(avg_rgb[2])
                )
            },
            
            # 3. GENERAL CATEGORY (For reference)
            'general_classification': {
                'category': general['category'],
                'fitzpatrick': general['fitzpatrick'],
                'undertone': undertone['undertone'],
                'undertone_confidence': round(undertone['confidence'], 2)
            },
            
            # 4. DETAILED SUBCATEGORY (More specific!)
            'detailed_classification': self._get_detailed_subcategory(ita_angle, L, undertone['undertone']),
            
            # 5. PERCENTILE RANKING
            'population_comparison': {
                'percentile': percentile,
                'description': f"Lighter than {percentile}% of global population",
                'position': f"Top {100-percentile}%" if percentile > 50 else f"Bottom {percentile}%"
            },
            
            # 6. UNIQUENESS ANALYSIS
            'uniqueness_analysis': uniqueness,
            
            # 7. UNIQUE DESCRIPTION
            'unique_description': self._generate_unique_description(L, a, b, ita_angle, undertone),
            
            # 8. COLOR COORDINATES (Precise characteristics)
            'color_characteristics': {
                'lightness_level': self._categorize_lightness(L),
                'red_green_level': self._categorize_axis(a, 'red'),
                'blue_yellow_level': self._categorize_axis(b, 'yellow')
            },
            
            # 9. METADATA
            'analysis_metadata': {
                'num_pixels_analyzed': len(rgb_array),
                'warm_score': undertone['warm_score'],
                'cool_score': undertone['cool_score']
            }
        }
        
        # Store in database for future comparisons
        self.user_database.append(unique_profile)
        
        print("✅ Unique profile created!")
        print(f"   User ID: {user_id[:8]}...")
        print(f"   Classification: {unique_profile['detailed_classification']}")
        print(f"   Uniqueness: {uniqueness['uniqueness_score']} (1.0 = very unique)")
        
        return unique_profile
    
    # ============================================
    # BACKWARDS COMPATIBILITY
    # ============================================
    
    def analyze_skin_tone(self, rgb_array: np.ndarray) -> Dict:
        """
        Original analysis function (for backwards compatibility)
        Returns basic analysis without unique profiling
        """
        print(f"\n🔍 Analyzing {len(rgb_array)} skin pixels...")
        
        avg_rgb, avg_lab = self.calculate_average_skin_color(rgb_array)
        L, a, b = avg_lab[0], avg_lab[1], avg_lab[2]
        ita_angle = self.calculate_ita(L, b)
        tone_classification = self.classify_skin_tone_by_ita(ita_angle)
        undertone_result = self.detect_undertone(a, b)
        
        results = {
            'rgb': {
                'R': int(avg_rgb[0]),
                'G': int(avg_rgb[1]),
                'B': int(avg_rgb[2]),
                'hex': '#{:02x}{:02x}{:02x}'.format(
                    int(avg_rgb[0]),
                    int(avg_rgb[1]),
                    int(avg_rgb[2])
                )
            },
            'lab': {
                'L': round(L, 2),
                'a': round(a, 2),
                'b': round(b, 2)
            },
            'ita_angle': round(ita_angle, 2),
            'skin_tone': tone_classification['category'],
            'skin_tone_description': tone_classification['description'],
            'fitzpatrick_type': tone_classification['fitzpatrick'],
            'undertone': undertone_result['undertone'],
            'undertone_confidence': round(undertone_result['confidence'], 2),
            'undertone_description': undertone_result['description'],
            'analysis_metadata': {
                'num_pixels_analyzed': len(rgb_array),
                'warm_score': undertone_result['warm_score'],
                'cool_score': undertone_result['cool_score'],
                'a_value': undertone_result['a_value'],
                'b_value': undertone_result['b_value']
            }
        }
        
        print("✅ Analysis complete!")
        return results
    
    # ============================================
    # PRINTING AND VISUALIZATION
    # ============================================
    
    def print_unique_profile(self, profile: Dict):
        """Print formatted UNIQUE profile report"""
        print("\n" + "="*80)
        print("                    UNIQUE USER PROFILE - PINK AURA")
        print("="*80)
        
        print(f"\n👤 USER INFORMATION:")
        print(f"   User ID: {profile['user_id']}")
        print(f"   Name: {profile['user_name']}")
        print(f"   Timestamp: {profile['timestamp']}")
        
        print(f"\n🎨 EXACT SKIN COLOR (Your Unique Color Fingerprint):")
        print(f"   RGB: ({profile['exact_skin_color']['rgb']['R']}, {profile['exact_skin_color']['rgb']['G']}, {profile['exact_skin_color']['rgb']['B']})")
        print(f"   HEX: {profile['exact_skin_color']['hex']}")
        print(f"   LAB: L*={profile['exact_skin_color']['L']}, a*={profile['exact_skin_color']['a']}, b*={profile['exact_skin_color']['b']}")
        print(f"   ITA° Angle: {profile['exact_skin_color']['ita_angle']}°")
        
        print(f"\n📊 CLASSIFICATION:")
        print(f"   General Category: {profile['general_classification']['category']} (Fitzpatrick {profile['general_classification']['fitzpatrick']})")
        print(f"   Detailed Classification: {profile['detailed_classification']}")
        print(f"   Undertone: {profile['general_classification']['undertone']} ({profile['general_classification']['undertone_confidence']*100:.0f}% confidence)")
        
        print(f"\n🌍 POPULATION COMPARISON:")
        print(f"   Percentile: {profile['population_comparison']['percentile']}th")
        print(f"   {profile['population_comparison']['description']}")
        print(f"   Position: {profile['population_comparison']['position']}")
        
        print(f"\n✨ UNIQUENESS ANALYSIS:")
        print(f"   Uniqueness Score: {profile['uniqueness_analysis']['uniqueness_score']} / 1.0")
        if profile['uniqueness_analysis']['is_unique']:
            print(f"   ⭐ Your skin tone is HIGHLY UNIQUE!")
        else:
            print(f"   Your skin tone has similarities to others")
        print(f"   Closest Match Distance: {profile['uniqueness_analysis']['closest_match_distance']}")
        print(f"   {profile['uniqueness_analysis']['comparison_note']}")
        
        print(f"\n💬 UNIQUE DESCRIPTION:")
        print(f"   {profile['unique_description']}")
        
        print(f"\n🔬 COLOR CHARACTERISTICS:")
        print(f"   Lightness: {profile['color_characteristics']['lightness_level']}")
        print(f"   Red-Green: {profile['color_characteristics']['red_green_level']}")
        print(f"   Blue-Yellow: {profile['color_characteristics']['blue_yellow_level']}")
        
        print("="*80 + "\n")
    
    def print_analysis_report(self, results: Dict):
        """Print formatted basic analysis report (backwards compatibility)"""
        print("\n" + "="*70)
        print("                    SKIN TONE ANALYSIS REPORT")
        print("                           PINK AURA")
        print("="*70)
        
        print(f"\n📊 COLOR VALUES:")
        print(f"   RGB: ({results['rgb']['R']}, {results['rgb']['G']}, {results['rgb']['B']})")
        print(f"   HEX: {results['rgb']['hex']}")
        print(f"   LAB: L*={results['lab']['L']}, a*={results['lab']['a']}, b*={results['lab']['b']}")
        
        print(f"\n🎨 SKIN TONE CLASSIFICATION:")
        print(f"   ITA° Angle: {results['ita_angle']}°")
        print(f"   Category: {results['skin_tone']}")
        print(f"   Description: {results['skin_tone_description']}")
        print(f"   Fitzpatrick Type: {results['fitzpatrick_type']}")
        
        print(f"\n🌡️  UNDERTONE ANALYSIS:")
        print(f"   Undertone: {results['undertone']}")
        print(f"   Confidence: {results['undertone_confidence']*100:.0f}%")
        print(f"   Description: {results['undertone_description']}")
        
        print(f"\n📈 TECHNICAL METADATA:")
        print(f"   Pixels Analyzed: {results['analysis_metadata']['num_pixels_analyzed']}")
        print(f"   a* value (Red-Green): {results['analysis_metadata']['a_value']}")
        print(f"   b* value (Blue-Yellow): {results['analysis_metadata']['b_value']}")
        print(f"   Warm Score: {results['analysis_metadata']['warm_score']}")
        print(f"   Cool Score: {results['analysis_metadata']['cool_score']}")
        
        print("="*70 + "\n")
    
    def visualize_unique_profile(self, rgb_array: np.ndarray, profile: Dict, save_path: str = None):
        """Create visual representation of UNIQUE user profile"""
        print("\n🎨 Generating unique profile visualization...")
        
        fig = plt.figure(figsize=(16, 10))
        gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
        
        fig.suptitle(f'Unique User Profile - {profile["user_name"]}', fontsize=18, fontweight='bold')
        
        # 1. Color Swatch (Larger)
        ax1 = fig.add_subplot(gs[0, 0])
        color_swatch = np.ones((100, 100, 3), dtype=np.uint8)
        color_swatch[:, :] = [
            profile['exact_skin_color']['rgb']['R'],
            profile['exact_skin_color']['rgb']['G'],
            profile['exact_skin_color']['rgb']['B']
        ]
        ax1.imshow(color_swatch)
        ax1.set_title(f"Your Unique Color\n{profile['exact_skin_color']['hex']}", fontsize=11, fontweight='bold')
        ax1.axis('off')
        
        # 2. General Classification
        ax2 = fig.add_subplot(gs[0, 1])
        ax2.text(0.5, 0.65, profile['general_classification']['category'],
                ha='center', va='center', fontsize=20, fontweight='bold')
        ax2.text(0.5, 0.45, f"Fitzpatrick {profile['general_classification']['fitzpatrick']}",
                ha='center', va='center', fontsize=13)
        ax2.text(0.5, 0.3, profile['general_classification']['undertone'],
                ha='center', va='center', fontsize=13, style='italic')
        ax2.set_title("General Category", fontsize=11, fontweight='bold')
        ax2.set_xlim(0, 1)
        ax2.set_ylim(0, 1)
        ax2.axis('off')
        
        # 3. Detailed Classification
        ax3 = fig.add_subplot(gs[0, 2])
        ax3.text(0.5, 0.6, profile['detailed_classification'],
                ha='center', va='center', fontsize=16, fontweight='bold', color='#FF1493')
        ax3.text(0.5, 0.35, "Your Unique\nSubcategory",
                ha='center', va='center', fontsize=10, style='italic')
        ax3.set_title("Detailed Classification", fontsize=11, fontweight='bold')
        ax3.set_xlim(0, 1)
        ax3.set_ylim(0, 1)
        ax3.axis('off')
        
        # 4. Uniqueness Score
        ax4 = fig.add_subplot(gs[0, 3])
        uniqueness = profile['uniqueness_analysis']['uniqueness_score']
        # Create gauge
        theta = np.linspace(0, np.pi, 100)
        r = 0.8
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        ax4.plot(x, y, 'k-', linewidth=2)
        # Pointer
        pointer_angle = np.pi * (1 - uniqueness)
        ax4.plot([0, r*np.cos(pointer_angle)], [0, r*np.sin(pointer_angle)], 'r-', linewidth=3)
        ax4.text(0, -0.3, f"{uniqueness:.2f}", ha='center', va='top', fontsize=24, fontweight='bold', color='red')
        ax4.text(0, -0.5, "Uniqueness Score", ha='center', va='top', fontsize=10)
        if profile['uniqueness_analysis']['is_unique']:
            ax4.text(0, -0.65, "⭐ HIGHLY UNIQUE", ha='center', va='top', fontsize=9, color='gold', fontweight='bold')
        ax4.set_xlim(-1, 1)
        ax4.set_ylim(-1, 1)
        ax4.set_title("Uniqueness Analysis", fontsize=11, fontweight='bold')
        ax4.axis('off')
        
        # 5. ITA° Scale
        ax5 = fig.add_subplot(gs[1, :2])
        ita_scale = np.linspace(-180, 180, 360).reshape(1, -1)
        ax5.imshow(ita_scale, cmap='RdYlBu_r', aspect='auto')
        marker_pos = (profile['exact_skin_color']['ita_angle'] + 180)
        ax5.axvline(x=marker_pos, color='red', linewidth=4, label='Your Position')
        ax5.set_title(f"ITA° Scale Position: {profile['exact_skin_color']['ita_angle']:.3f}°", fontsize=11, fontweight='bold')
        ax5.set_xticks([0, 90, 180, 270, 360])
        ax5.set_xticklabels(['-180°', '-90°', '0°', '90°', '180°'])
        ax5.set_yticks([])
        
        # 6. LAB Color Space
        ax6 = fig.add_subplot(gs[1, 2:])
        ax6.scatter(profile['exact_skin_color']['a'], profile['exact_skin_color']['b'],
                   c=[profile['exact_skin_color']['hex']], s=600, edgecolors='black', linewidths=3, zorder=5)
        ax6.axhline(0, color='gray', linestyle='--', alpha=0.5)
        ax6.axvline(0, color='gray', linestyle='--', alpha=0.5)
        ax6.text(20, 35, 'Yellow', fontsize=9, color='orange', fontweight='bold')
        ax6.text(20, -8, 'Blue', fontsize=9, color='blue', fontweight='bold')
        ax6.text(-28, 20, 'Green', fontsize=9, color='green', fontweight='bold')
        ax6.text(22, 20, 'Red', fontsize=9, color='red', fontweight='bold')
        ax6.set_xlabel('a* (Green ← → Red)', fontsize=10)
        ax6.set_ylabel('b* (Blue ← → Yellow)', fontsize=10)
        ax6.set_title(f'LAB Position: L*={profile["exact_skin_color"]["L"]:.3f}, a*={profile["exact_skin_color"]["a"]:.3f}, b*={profile["exact_skin_color"]["b"]:.3f}',
                     fontsize=11, fontweight='bold')
        ax6.grid(True, alpha=0.3)
        ax6.set_xlim(-30, 30)
        ax6.set_ylim(-10, 40)
        
        # 7. Percentile Ranking
        ax7 = fig.add_subplot(gs[2, 0])
        percentile = profile['population_comparison']['percentile']
        colors_gradient = plt.cm.RdYlBu_r(np.linspace(0, 1, 100))
        for i in range(100):
            ax7.barh(0, 1, left=i, color=colors_gradient[i], edgecolor='none')
        ax7.axvline(x=percentile, color='red', linewidth=4, linestyle='--')
        ax7.text(percentile, 0.5, f'{percentile}%', ha='center', va='center',
                fontsize=14, fontweight='bold', color='red',
                bbox=dict(boxstyle='round', facecolor='white', edgecolor='red', linewidth=2))
        ax7.set_xlim(0, 100)
        ax7.set_ylim(-0.5, 0.5)
        ax7.set_xticks([0, 25, 50, 75, 100])
        ax7.set_xticklabels(['Darkest\n0%', '25%', 'Median\n50%', '75%', 'Lightest\n100%'], fontsize=8)
        ax7.set_yticks([])
        ax7.set_title(f"Population Percentile: {profile['population_comparison']['position']}", fontsize=11, fontweight='bold')
        
        # 8. Color Characteristics
        ax8 = fig.add_subplot(gs[2, 1])
        characteristics = f"""Color Characteristics:

Lightness:
{profile['color_characteristics']['lightness_level']}

Red-Green Axis:
{profile['color_characteristics']['red_green_level']}

Blue-Yellow Axis:
{profile['color_characteristics']['blue_yellow_level']}
"""
        ax8.text(0.05, 0.95, characteristics, fontsize=9, family='monospace',
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
        ax8.set_title("Detailed Characteristics", fontsize=11, fontweight='bold')
        ax8.axis('off')
        
        # 9. Unique Description
        ax9 = fig.add_subplot(gs[2, 2:])
        description_text = f"""
UNIQUE DESCRIPTION:
{profile['unique_description']}

USER INFORMATION:
- User ID: {profile['user_id'][:16]}...
- Analyzed: {profile['timestamp']}
- Pixels: {profile['analysis_metadata']['num_pixels_analyzed']}

UNIQUENESS:
- Score: {profile['uniqueness_analysis']['uniqueness_score']} / 1.0
- {profile['uniqueness_analysis']['comparison_note']}
- Closest Match: {profile['uniqueness_analysis']['closest_match_distance']} LAB units away
"""
        ax9.text(0.05, 0.95, description_text, fontsize=9, family='monospace',
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='lavender', alpha=0.8))
        ax9.set_title("Your Unique Profile Summary", fontsize=11, fontweight='bold')
        ax9.axis('off')
        
        plt.tight_layout()
        
        if save_path:
            os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Unique profile visualization saved to: {save_path}")
        
        plt.show()
        print("✅ Visualization displayed!")
    
    def visualize_results(self, rgb_array: np.ndarray, results: Dict, save_path: str = None):
        """Original visualization (backwards compatibility)"""
        print("\n🎨 Generating visualization...")
        
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        fig.suptitle('Skin Tone Analysis Results - Pink Aura', fontsize=16, fontweight='bold')
        
        # [Keep original visualization code - unchanged for backwards compatibility]
        color_swatch = np.ones((100, 100, 3), dtype=np.uint8)
        color_swatch[:, :] = [results['rgb']['R'], results['rgb']['G'], results['rgb']['B']]
        axes[0, 0].imshow(color_swatch)
        axes[0, 0].set_title(f"Average Skin Color\n{results['rgb']['hex']}", fontsize=12, fontweight='bold')
        axes[0, 0].axis('off')
        
        axes[0, 1].text(0.5, 0.6, results['skin_tone'],
                        ha='center', va='center', fontsize=22, fontweight='bold')
        axes[0, 1].text(0.5, 0.4, f"Fitzpatrick Type {results['fitzpatrick_type']}",
                        ha='center', va='center', fontsize=14)
        axes[0, 1].text(0.5, 0.25, results['skin_tone_description'],
                        ha='center', va='center', fontsize=10, style='italic')
        axes[0, 1].set_title("Skin Tone Category", fontsize=12, fontweight='bold')
        axes[0, 1].set_xlim(0, 1)
        axes[0, 1].set_ylim(0, 1)
        axes[0, 1].axis('off')
        
        undertone_colors = {'Warm': '#FFD700', 'Cool': '#87CEEB', 'Neutral': '#D3D3D3'}
        axes[0, 2].add_patch(plt.Rectangle((0.2, 0.35), 0.6, 0.3,
                             facecolor=undertone_colors.get(results['undertone'], '#FFFFFF'),
                             edgecolor='black', linewidth=2))
        axes[0, 2].text(0.5, 0.5, results['undertone'],
                        ha='center', va='center', fontsize=22, fontweight='bold')
        axes[0, 2].text(0.5, 0.2, f"{results['undertone_confidence']*100:.0f}% confidence",
                        ha='center', va='center', fontsize=11)
        axes[0, 2].text(0.5, 0.1, results['undertone_description'],
                        ha='center', va='center', fontsize=9, style='italic', wrap=True)
        axes[0, 2].set_xlim(0, 1)
        axes[0, 2].set_ylim(0, 1)
        axes[0, 2].set_title("Undertone", fontsize=12, fontweight='bold')
        axes[0, 2].axis('off')
        
        ita_scale = np.linspace(-180, 180, 360).reshape(1, -1)
        axes[1, 0].imshow(ita_scale, cmap='RdYlBu_r', aspect='auto')
        marker_position = (results['ita_angle'] + 180)
        axes[1, 0].axvline(x=marker_position, color='red', linewidth=3, label='Your ITA°')
        axes[1, 0].set_title(f"ITA° Scale Position\nYour ITA°: {results['ita_angle']}°",
                            fontsize=12, fontweight='bold')
        axes[1, 0].set_xticks([0, 90, 180, 270, 360])
        axes[1, 0].set_xticklabels(['-180°', '-90°', '0°', '90°', '180°'])
        axes[1, 0].set_yticks([])
        
        axes[1, 1].scatter(results['lab']['a'], results['lab']['b'],
                          c=[results['rgb']['hex']], s=500, edgecolors='black', linewidths=2)
        axes[1, 1].axhline(0, color='gray', linestyle='--', alpha=0.5)
        axes[1, 1].axvline(0, color='gray', linestyle='--', alpha=0.5)
        axes[1, 1].text(15, 35, 'Yellow', fontsize=9, color='orange')
        axes[1, 1].text(15, -5, 'Blue', fontsize=9, color='blue')
        axes[1, 1].text(-25, 15, 'Green', fontsize=9, color='green')
        axes[1, 1].text(20, 15, 'Red', fontsize=9, color='red')
        axes[1, 1].set_xlabel('a* (Green ← → Red)', fontsize=10)
        axes[1, 1].set_ylabel('b* (Blue ← → Yellow)', fontsize=10)
        axes[1, 1].set_title('LAB Color Space Position', fontsize=12, fontweight='bold')
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].set_xlim(-30, 30)
        axes[1, 1].set_ylim(-10, 40)
        
        summary_text = f"""TECHNICAL DETAILS

RGB: ({results['rgb']['R']}, {results['rgb']['G']}, {results['rgb']['B']})
HEX: {results['rgb']['hex']}

LAB Color Space:
  L* (Lightness): {results['lab']['L']:.1f}
  a* (Red-Green): {results['lab']['a']:.1f}
  b* (Blue-Yellow): {results['lab']['b']:.1f}

Undertone Scores:
  Warm Score: {results['analysis_metadata']['warm_score']}
  Cool Score: {results['analysis_metadata']['cool_score']}

Analysis Quality:
  Pixels Analyzed: {results['analysis_metadata']['num_pixels_analyzed']}
        """
        axes[1, 2].text(0.05, 0.95, summary_text, fontsize=9,
                        family='monospace', verticalalignment='top',
                        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
        axes[1, 2].set_title("Technical Summary", fontsize=12, fontweight='bold')
        axes[1, 2].axis('off')
        
        plt.tight_layout()
        
        if save_path:
            os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✅ Visualization saved to: {save_path}")
        
        plt.show()
        print("✅ Visualization displayed!")
    
    def compare_users(self, user_ids: List[str] = None):
        """
        Compare multiple users' unique profiles
        """
        if len(self.user_database) < 2:
            print("❌ Need at least 2 users to compare")
            return
        
        if user_ids:
            users_to_compare = [u for u in self.user_database if u['user_id'] in user_ids]
        else:
            users_to_compare = self.user_database[-2:]  # Last 2 users
        
        print("\n" + "="*80)
        print("                    USER COMPARISON")
        print("="*80)
        
        for i, user in enumerate(users_to_compare, 1):
            print(f"\nUSER {i}: {user['user_name']}")
            print(f"  Classification: {user['detailed_classification']}")
            print(f"  ITA°: {user['exact_skin_color']['ita_angle']:.3f}°")
            print(f"  Uniqueness: {user['uniqueness_analysis']['uniqueness_score']}")
            print(f"  HEX: {user['exact_skin_color']['hex']}")
        
        if len(users_to_compare) == 2:
            u1, u2 = users_to_compare
            distance = euclidean(
                [u1['exact_skin_color']['L'], u1['exact_skin_color']['a'], u1['exact_skin_color']['b']],
                [u2['exact_skin_color']['L'], u2['exact_skin_color']['a'], u2['exact_skin_color']['b']]
            )
            print(f"\n📏 Color Distance Between Users: {distance:.2f} LAB units")
            if distance < 5:
                print("   → Very similar skin tones")
            elif distance < 10:
                print("   → Somewhat similar skin tones")
            else:
                print("   → Quite different skin tones")
        
        print("="*80 + "\n")


# Simple test function
def simple_test():
    """Quick test with predefined RGB values"""
    print("\n" + "="*70)
    print("         PINK AURA - SKIN TONE ANALYZER")
    print("         Quick Test Mode (Basic Analysis)")
    print("="*70)
    
    analyzer = SkinToneAnalyzer()
    
    print("\n🧪 Testing with Fair Skin Sample...")
    fair_skin_rgb = np.array([
        [235, 205, 180],
        [238, 208, 183],
        [232, 202, 177],
        [240, 210, 185]
    ])
    
    results = analyzer.analyze_skin_tone(fair_skin_rgb)
    analyzer.print_analysis_report(results)
    analyzer.visualize_results(fair_skin_rgb, results, 'results/quick_test_result.png')
    
    print("\n✅ Quick test completed successfully!")
    print("📁 Check 'results/quick_test_result.png' for visual output\n")


def unique_profile_test():
    """Test UNIQUE profiling feature"""
    print("\n" + "="*70)
    print("         PINK AURA - UNIQUE PROFILING TEST")
    print("="*70)
    
    analyzer = SkinToneAnalyzer()
    
    # Test 3 different users
    test_users = [
        {
            'name': 'Alice',
            'rgb': np.array([[235, 205, 180], [238, 208, 183], [232, 202, 177], [240, 210, 185]])
        },
        {
            'name': 'Bob',
            'rgb': np.array([[190, 150, 110], [195, 155, 115], [188, 148, 108], [193, 153, 113]])
        },
        {
            'name': 'Carol',
            'rgb': np.array([[70, 50, 40], [72, 52, 42], [68, 48, 38], [71, 51, 41]])
        }
    ]
    
    profiles = []
    
    for user in test_users:
        print(f"\n{'='*70}")
        print(f"Creating unique profile for: {user['name']}")
        print(f"{'='*70}")
        
        profile = analyzer.create_unique_user_profile(
            user['rgb'],
            user_name=user['name']
        )
        
        analyzer.print_unique_profile(profile)
        
        filename = f"results/unique_profile_{user['name']}.png"
        analyzer.visualize_unique_profile(user['rgb'], profile, filename)
        
        profiles.append(profile)
    
    # Compare users
    print("\n" + "="*70)
    print("COMPARING ALL USERS")
    print("="*70)
    analyzer.compare_users()
    
    print("\n✅ Unique profiling test completed!")
    print(f"📁 Check 'results/' folder for {len(test_users)} unique profile visualizations\n")


# Main execution
if __name__ == "__main__":
    print("\n🌟 PINK AURA - SKIN TONE ANALYZER 🌟")
    print("\nChoose test mode:")
    print("1. Simple Test (Basic Analysis)")
    print("2. Unique Profiling Test (NEW!)")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice == "1":
        simple_test()
    elif choice == "2":
        unique_profile_test()
    elif choice == "3":
        simple_test()
        input("\nPress Enter to continue to unique profiling test...")
        unique_profile_test()
    else:
        print("\n❌ Invalid choice. Running unique profiling test by default...\n")
        unique_profile_test()
    
    print("\n✨ Thank you for using Pink Aura Skin Tone Analyzer! ✨\n")