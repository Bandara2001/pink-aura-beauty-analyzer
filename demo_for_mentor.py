"""
Pink Aura - Skin Tone Analysis Demo with UNIQUE PROFILING
Prepared for Wednesday Mentor Meeting
Member 2 - Skin Tone Classification Module
"""

from skin_tone_classifier import SkinToneAnalyzer
import numpy as np
import os

def run_comprehensive_demo():
    """Comprehensive demonstration with UNIQUE profiling"""
    print("="*80)
    print("          PINK AURA - UNIQUE SKIN TONE PROFILING DEMONSTRATION")
    print("                    Member 2 - Wednesday Demo")
    print("="*80)
    print("\nThis demo showcases our UPGRADED skin tone classification system")
    print("with UNIQUE USER PROFILING capabilities!")
    print("\nKey Features:")
    print("  ✅ Exact LAB color values (unique for each user)")
    print("  ✅ Detailed subcategories (beyond 6 basic categories)")
    print("  ✅ Percentile rankings")
    print("  ✅ Uniqueness scoring")
    print("  ✅ Personalized descriptions\n")
    
    analyzer = SkinToneAnalyzer()
    os.makedirs('results', exist_ok=True)
    
    # Demo test cases
    test_cases = [
        {
            'name': 'Emma (Very Fair-Cool)',
            'rgb': np.array([[255, 228, 225], [250, 223, 220], [253, 226, 223], [248, 220, 218]]),
        },
        {
            'name': 'Sophia (Fair-Warm)',
            'rgb': np.array([[235, 205, 180], [238, 208, 183], [232, 202, 177], [240, 210, 185]]),
        },
        {
            'name': 'Olivia (Intermediate-Neutral)',
            'rgb': np.array([[194, 150, 110], [198, 154, 114], [191, 147, 107], [196, 152, 112]]),
        },
        {
            'name': 'Ava (Tan-Warm)',
            'rgb': np.array([[168, 125, 85], [172, 129, 89], [165, 122, 82], [170, 127, 87]]),
        },
        {
            'name': 'Mia (Brown-Cool)',
            'rgb': np.array([[120, 85, 65], [118, 83, 63], [122, 87, 67], [116, 81, 61]]),
        },
        {
            'name': 'Isabella (Dark-Neutral)',
            'rgb': np.array([[70, 50, 40], [72, 52, 42], [68, 48, 38], [71, 51, 41]]),
        }
    ]
    
    print("\n" + "="*80)
    print("CREATING UNIQUE PROFILES FOR 6 DIFFERENT USERS")
    print("="*80 + "\n")
    
    profiles = []
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n{'═'*80}")
        print(f"USER #{i}: {test['name']}")
        print(f"{'═'*80}")
        
        # Create unique profile
        profile = analyzer.create_unique_user_profile(
            test['rgb'],
            user_name=test['name']
        )
        
        # Print profile
        analyzer.print_unique_profile(profile)
        
        # Generate visualization
        filename = f"results/unique_demo_{i}_{test['name'].replace(' ', '_').replace('(', '').replace(')', '')}.png"
        analyzer.visualize_unique_profile(test['rgb'], profile, filename)
        
        profiles.append(profile)
        
        print(f"\n   📊 Visualization saved: {filename}")
        print(f"   ⏸️  Press Enter to continue to next user...")
        input()
    
    # Summary
    print("\n" + "="*80)
    print("                        DEMO SUMMARY")
    print("="*80)
    print(f"\n✅ Unique Profiles Created: {len(profiles)}")
    print(f"📁 Output Location: results/ folder")
    print(f"📊 Visualizations Generated: {len(profiles)} files")
    
    print("\n🎯 KEY FEATURES DEMONSTRATED:")
    print("   ✅ Exact LAB values for each user (100% unique)")
    print("   ✅ Detailed subcategories (e.g., 'Porcelain-Cool', 'Light-Warm')")
    print("   ✅ Percentile rankings (e.g., 'Lighter than 75% of population')")
    print("   ✅ Uniqueness scoring (0.0 to 1.0)")
    print("   ✅ Personalized descriptions")
    print("   ✅ Color characteristic breakdown")
    
    print("\n📊 UNIQUENESS ANALYSIS:")
    for profile in profiles:
        print(f"   • {profile['user_name']}: Uniqueness = {profile['uniqueness_analysis']['uniqueness_score']}")
    
    print("\n🔬 COMPARISON BETWEEN USERS:")
    analyzer.compare_users()
    
    print("\n📈 NEXT STEPS:")
    print("   1. Integration with Member 1 (Face Detection)")
    print("   2. Pass unique profiles to Member 3 (Product Recommendations)")
    print("   3. Store user profiles with QR codes for download")
    print("   4. Auto-delete after 24 hours")
    
    print("="*80 + "\n")
    
    return profiles


def interactive_unique_test():
    """Interactive test for unique profiling"""
    print("\n" + "="*80)
    print("         INTERACTIVE UNIQUE SKIN TONE PROFILING")
    print("="*80)
    print("\nEnter RGB values to create a unique user profile")
    print("(Press Ctrl+C to exit)\n")
    
    analyzer = SkinToneAnalyzer()
    
    while True:
        try:
            print("\n" + "─"*80)
            user_name = input("Enter user name (or press Enter for default): ").strip()
            if not user_name:
                user_name = None
            
            r = int(input("Enter R value (0-255): "))
            g = int(input("Enter G value (0-255): "))
            b = int(input("Enter B value (0-255): "))
            
            if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
                print("❌ Error: RGB values must be between 0 and 255")
                continue
            
            # Create unique profile
            rgb_array = np.array([[r, g, b]])
            
            profile = analyzer.create_unique_user_profile(
                rgb_array,
                user_name=user_name
            )
            
            analyzer.print_unique_profile(profile)
            
            # Ask if user wants visualization
            save_viz = input("\nGenerate visualization? (y/n): ").lower()
            if save_viz == 'y':
                filename = f"results/interactive_unique_{profile['user_id'][:8]}.png"
                analyzer.visualize_unique_profile(rgb_array, profile, filename)
            
            # Continue?
            cont = input("\nAnalyze another user? (y/n): ").lower()
            if cont != 'y':
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Exiting interactive mode...")
            break
        except ValueError:
            print("❌ Error: Please enter valid integer values")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n✅ Interactive test completed!")
    
    # Show comparison if multiple users
    if len(analyzer.user_database) > 1:
        print("\n" + "="*80)
        print("COMPARING ALL ANALYZED USERS")
        print("="*80)
        analyzer.compare_users()
    
    print()


def show_uniqueness_demo():
    """
    Special demo to show how 3 similar-looking colors are actually unique
    """
    print("\n" + "="*80)
    print("    UNIQUENESS DEMONSTRATION: Similar vs. Unique")
    print("="*80)
    print("\nShowing how even similar-looking skin tones are uniquely different!\n")
    
    analyzer = SkinToneAnalyzer()
    
    # Three Fair skin tones that look similar
    similar_users = [
        {
            'name': 'User A',
            'rgb': np.array([[235, 205, 180], [238, 208, 183], [232, 202, 177]])
        },
        {
            'name': 'User B',
            'rgb': np.array([[238, 208, 183], [240, 210, 185], [236, 206, 181]])
        },
        {
            'name': 'User C',
            'rgb': np.array([[232, 202, 177], [234, 204, 179], [230, 200, 175]])
        }
    ]
    
    print("All three users appear to have 'Fair' skin, but let's see their unique profiles:\n")
    
    profiles = []
    for user in similar_users:
        profile = analyzer.create_unique_user_profile(user['rgb'], user_name=user['name'])
        profiles.append(profile)
        
        print(f"\n{user['name']}:")
        print(f"  General: {profile['general_classification']['category']}")
        print(f"  Detailed: {profile['detailed_classification']}")
        print(f"  ITA°: {profile['exact_skin_color']['ita_angle']:.3f}°")
        print(f"  LAB: L*={profile['exact_skin_color']['L']:.3f}, a*={profile['exact_skin_color']['a']:.3f}, b*={profile['exact_skin_color']['b']:.3f}")
        print(f"  HEX: {profile['exact_skin_color']['hex']}")
        print(f"  Uniqueness: {profile['uniqueness_analysis']['uniqueness_score']}")
    
    print("\n" + "="*80)
    print("CONCLUSION:")
    print("="*80)
    print("Even though all three are classified as 'Fair' skin generally,")
    print("each user has a UNIQUE color fingerprint with:")
    print("  • Different ITA° angles")
    print("  • Different LAB values")
    print("  • Different HEX codes")
    print("  • Different detailed classifications")
    print("\nThis allows for PERSONALIZED product recommendations!")
    print("="*80 + "\n")
    
    return profiles


if __name__ == "__main__":
    print("\n🌟 PINK AURA - UNIQUE SKIN TONE PROFILING DEMO 🌟")
    print("\nChoose demo mode:")
    print("1. Comprehensive Demo (6 unique user profiles)")
    print("2. Interactive Test (manual RGB input)")
    print("3. Uniqueness Demonstration (3 similar users)")
    print("4. Run All")
    
    choice = input("\nEnter choice (1/2/3/4): ").strip()
    
    if choice == "1":
        profiles = run_comprehensive_demo()
    elif choice == "2":
        interactive_unique_test()
    elif choice == "3":
        profiles = show_uniqueness_demo()
    elif choice == "4":
        profiles = run_comprehensive_demo()
        input("\nPress Enter to continue to uniqueness demonstration...")
        show_uniqueness_demo()
        input("\nPress Enter to continue to interactive mode...")
        interactive_unique_test()
    else:
        print("\n❌ Invalid choice. Running comprehensive demo by default...\n")
        profiles = run_comprehensive_demo()
    
    print("\n✨ Thank you for using Pink Aura Unique Skin Tone Profiling! ✨\n")