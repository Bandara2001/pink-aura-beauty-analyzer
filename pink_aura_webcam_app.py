"""
Pink Aura - Complete Webcam Application
Full pipeline: Webcam → Face Detection → Skin Analysis → Recommendations

User enters name → Capture photo → Analyze → Show results
"""

import cv2
import numpy as np
from datetime import datetime
import os
from face_skin_extractor import FaceSkinExtractor
from skin_tone_classifier import SkinToneAnalyzer
from color_recommender import ColorRecommender
from dress_palette_generator import DressPaletteGenerator

class PinkAuraApp:
    """
    Complete Pink Aura application with webcam integration
    """
    
    def __init__(self):
        print("\n" + "="*80)
        print("                    PINK AURA - BEAUTY ANALYSIS SYSTEM")
        print("="*80)
        print("\nInitializing system...")
        
        # Initialize all modules
        self.face_extractor = FaceSkinExtractor()
        self.skin_analyzer = SkinToneAnalyzer()
        self.color_recommender = ColorRecommender()
        self.dress_generator = DressPaletteGenerator()
        
        # Create results directory
        os.makedirs('results', exist_ok=True)
        
        print("\n✅ All systems initialized!")
        print("="*80 + "\n")
    
    def capture_photo_from_webcam(self, camera_index: int = 0):
        """
        Capture photo from webcam
        
        Args:
            camera_index: Camera device index (0 for default)
            
        Returns:
            Captured image or None
        """
        print("\n📸 Opening webcam...")
        print("=" * 60)
        print("INSTRUCTIONS:")
        print("  • Position your face in the frame")
        print("  • Ensure good lighting")
        print("  • Press SPACE to capture photo")
        print("  • Press ESC to cancel")
        print("=" * 60 + "\n")
        
        cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
        
        if not cap.isOpened():
            print("❌ Error: Could not open webcam")
            return None
        
        # Set camera properties for better quality
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        captured_image = None
        
        while True:
            ret, frame = cap.read()
            
            if not ret:
                print("❌ Error: Could not read frame")
                break
            
            # Add text overlay
            display_frame = frame.copy()
            cv2.putText(display_frame, "Pink Aura - Beauty Analysis", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 105, 180), 2)
            cv2.putText(display_frame, "Press SPACE to capture | ESC to cancel", 
                       (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Show frame
            cv2.imshow('Pink Aura - Webcam', display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == 27:  # ESC
                print("\n❌ Capture cancelled")
                break
            elif key == 32:  # SPACE
                print("\n📸 Photo captured!")
                captured_image = frame.copy()
                break
        
        cap.release()
        cv2.destroyAllWindows()
        
        return captured_image
    
    def analyze_user(self, user_name: str, image: np.ndarray):
        """
        Complete analysis pipeline for one user
        
        Args:
            user_name: Name of the user
            image: Captured image (BGR format)
            
        Returns:
            Complete analysis results
        """
        print("\n" + "="*80)
        print(f"                    ANALYZING USER: {user_name}")
        print("="*80)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # ============================================
        # STEP 1: FACE DETECTION & SKIN EXTRACTION
        # ============================================
        print("\n" + "─"*80)
        print("STEP 1: Face Detection & Skin Extraction (Member 1)")
        print("─"*80)
        
        skin_pixels = self.face_extractor.process_image(
            image,
            visualize=True,
            save_path=f'results/{user_name}_{timestamp}_face_extraction.png'
        )
        
        if skin_pixels is None or len(skin_pixels) < 100:
            print("\n❌ Error: Could not extract enough skin pixels")
            print("   Please try again with better lighting and face positioning")
            return None
        
        print(f"✅ Extracted {len(skin_pixels)} clean skin pixels")
        
        # ============================================
        # STEP 2: SKIN TONE ANALYSIS
        # ============================================
        print("\n" + "─"*80)
        print("STEP 2: Skin Tone Analysis (Member 2)")
        print("─"*80)
        
        user_profile = self.skin_analyzer.create_unique_user_profile(
            skin_pixels,
            user_name=user_name
        )
        
        print(f"\n✅ Skin tone analyzed:")
        print(f"   Category: {user_profile['general_classification']['category']}")
        print(f"   Undertone: {user_profile['general_classification']['undertone']}")
        print(f"   Detailed: {user_profile['detailed_classification']}")
        
        # ============================================
        # STEP 3: LIPSTICK RECOMMENDATIONS
        # ============================================
        print("\n" + "─"*80)
        print("STEP 3: Lipstick Color Recommendations (Member 3)")
        print("─"*80)
        
        lipstick_recs = self.color_recommender.get_all_recommendations(user_profile)
        
        print(f"\n✅ Lipstick colors recommended:")
        for color in lipstick_recs['lipstick_recommendations']['best_colors'][:3]:
            print(f"   • {color['color_name']} ({color['hex']})")
        
        # ============================================
        # STEP 4: DRESS COLOR PALETTE
        # ============================================
        print("\n" + "─"*80)
        print("STEP 4: Dress Color Palette (Member 4)")
        print("─"*80)
        
        dress_palette = self.dress_generator.generate_dress_palette(user_profile)
        
        print(f"\n✅ Dress colors generated:")
        for color in dress_palette['dress_colors']:
            print(f"   • {color['name']} ({color['hex']})")
        
        # ============================================
        # DISPLAY COMPLETE RESULTS
        # ============================================
        print("\n" + "="*80)
        print("                         COMPLETE RESULTS")
        print("="*80)
        
        self.skin_analyzer.print_unique_profile(user_profile)
        self.color_recommender.print_recommendations(lipstick_recs)
        self.dress_generator.print_dress_palette(dress_palette)
        
        # ============================================
        # SAVE VISUALIZATIONS
        # ============================================
        print("\n" + "="*80)
        print("                    SAVING VISUALIZATIONS")
        print("="*80)
        
        # Skin analysis visualization
        self.skin_analyzer.visualize_unique_profile(
            skin_pixels,
            user_profile,
            f'results/{user_name}_{timestamp}_skin_analysis.png'
        )
        
        # Dress palette visualization
        self.dress_generator.visualize_dress_palette(
            dress_palette,
            f'results/{user_name}_{timestamp}_dress_palette.png'
        )
        
        print(f"\n✅ All visualizations saved to 'results/' folder")
        print(f"   Files:")
        print(f"   • {user_name}_{timestamp}_face_extraction.png")
        print(f"   • {user_name}_{timestamp}_skin_analysis.png")
        print(f"   • {user_name}_{timestamp}_dress_palette.png")
        
        # ============================================
        # RETURN RESULTS
        # ============================================
        return {
            'user_name': user_name,
            'timestamp': timestamp,
            'skin_analysis': user_profile,
            'lipstick_recommendations': lipstick_recs,
            'dress_palette': dress_palette
        }
    
    def run(self):
        """
        Main application loop
        """
        while True:
            print("\n" + "="*80)
            print("                    PINK AURA - MAIN MENU")
            print("="*80)
            print("\n1. Analyze New User")
            print("2. Exit")
            
            choice = input("\nEnter your choice (1 or 2): ").strip()
            
            if choice == '2':
                print("\n👋 Thank you for using Pink Aura!")
                print("   Goodbye! ✨\n")
                break
            
            elif choice == '1':
                # Get user name
                print("\n" + "─"*80)
                user_name = input("Enter user name: ").strip()
                
                if not user_name:
                    print("❌ Error: Name cannot be empty")
                    continue
                
                print(f"\n✅ User name: {user_name}")
                
                # Capture photo
                image = self.capture_photo_from_webcam()
                
                if image is None:
                    print("\n❌ Photo capture failed. Please try again.")
                    continue
                
                # Analyze
                results = self.analyze_user(user_name, image)
                
                if results is None:
                    print("\n❌ Analysis failed. Please try again.")
                    continue
                
                print("\n" + "="*80)
                print("                    ANALYSIS COMPLETE!")
                print("="*80)
                print(f"\n✨ {user_name}, your personalized beauty profile is ready!")
                print(f"   Check the 'results/' folder for your reports.")
                
                # Ask if user wants to continue
                continue_choice = input("\nAnalyze another user? (y/n): ").strip().lower()
                if continue_choice != 'y':
                    print("\n👋 Thank you for using Pink Aura!")
                    print("   Goodbye! ✨\n")
                    break
            
            else:
                print("\n❌ Invalid choice. Please enter 1 or 2.")


# Main entry point
if __name__ == "__main__":
    try:
        app = PinkAuraApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted by user")
        print("   Goodbye! ✨\n")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()