"""
Pink Aura - Face Detection & Skin Extraction Module (IMPROVED)
Member 1 - Face Detection and Skin Region Extraction

IMPROVEMENTS:
- Better skin region selection (focuses on cheeks and forehead)
- Excludes shadows and hair
- Brightness-based filtering
- More accurate color extraction
"""

import cv2
import mediapipe as mp
import numpy as np
from typing import Tuple, Optional
import matplotlib
matplotlib.use('Agg')            # force non-GUI backend for worker threads
import matplotlib.pyplot as plt

class FaceSkinExtractor:
    """
    Extracts clean skin pixels from face images using MediaPipe Face Mesh
    IMPROVED VERSION - Better color accuracy
    """
    
    def __init__(self):
        """Initialize MediaPipe Face Mesh"""
        print("✅ Initializing Face Skin Extractor (Improved Version)...")
        
        # Initialize MediaPipe Face Mesh
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=True,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # MediaPipe drawing utilities
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        # Define facial region indices
        self._define_face_regions()
        
        print("✅ Face Skin Extractor initialized!")
    
    def _define_face_regions(self):
        """
        Define landmark indices for different facial regions
        IMPROVED: Focus on best skin areas (cheeks and forehead center)
        """
        
        # BEST SKIN REGIONS (Well-lit, clean areas)
        # Forehead center (avoiding hairline and edges)
        self.forehead_center = [
            10, 151, 9, 8, 168, 6, 197, 195, 5, 4,
            109, 108, 107, 103, 67, 69, 104, 68, 71
        ]
        
        # Left cheek (center area, avoiding edge shadows)
        self.left_cheek_center = [
            205, 207, 187, 123, 116, 117, 118, 119,
            100, 126, 209, 49, 131, 134, 51, 102,
            203, 206, 216, 212, 202, 204
        ]
        
        # Right cheek (center area, avoiding edge shadows)
        self.right_cheek_center = [
            425, 427, 411, 352, 345, 346, 347, 348,
            329, 355, 429, 279, 360, 363, 281, 331,
            423, 426, 436, 432, 422, 424
        ]
        
        # Nose bridge (optional - usually good skin area)
        self.nose_bridge = [
            8, 9, 151, 337, 299, 333, 298, 301, 368,
            6, 197, 195, 5, 4, 1, 19, 94, 2
        ]
        
        # Combine ONLY the best skin regions
        self.skin_indices = list(set(
            self.forehead_center + 
            self.left_cheek_center + 
            self.right_cheek_center +
            self.nose_bridge
        ))
        
        # NON-SKIN REGIONS (Exclude these completely)
        # Eyes (complete region)
        self.left_eye_indices = list(range(33, 42)) + list(range(133, 155)) + list(range(157, 173)) + [7, 163, 144, 145, 153, 154, 155]
        self.right_eye_indices = list(range(263, 272)) + list(range(362, 384)) + list(range(386, 398)) + [249, 390, 373, 374, 380, 381, 382]
        
        # Eyebrows (complete region)
        self.left_eyebrow_indices = [70, 63, 105, 66, 107, 55, 65, 52, 53, 46, 124, 35, 111, 117, 118, 119, 120, 121, 128, 245]
        self.right_eyebrow_indices = [300, 293, 334, 296, 336, 285, 295, 282, 283, 276, 353, 265, 340, 346, 347, 348, 349, 350, 357, 465]
        
        # Lips (complete region)
        self.lips_indices = [
            61, 185, 40, 39, 37, 0, 267, 269, 270, 409, 291,
            146, 91, 181, 84, 17, 314, 405, 321, 375, 291,
            308, 324, 318, 402, 317, 14, 87, 178, 88, 95,
            78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308,
            324, 318, 402, 317, 14, 87, 178, 88, 95
        ]
        
        # Hair and face edges (to exclude)
        self.hair_edge_indices = [
            10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288,
            397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136,
            172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109
        ]
        
        # Combine all non-skin regions
        self.exclude_indices = list(set(
            self.left_eye_indices + 
            self.right_eye_indices + 
            self.left_eyebrow_indices + 
            self.right_eyebrow_indices + 
            self.lips_indices +
            self.hair_edge_indices
        ))
    
    def detect_face(self, image: np.ndarray) -> Tuple[bool, Optional[object]]:
        """
        Detect face in image using MediaPipe
        
        Args:
            image: BGR image from OpenCV
            
        Returns:
            (success, face_landmarks) tuple
        """
        # Convert BGR to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Process image
        results = self.face_mesh.process(image_rgb)
        
        if results.multi_face_landmarks:
            print("✅ Face detected!")
            return True, results.multi_face_landmarks[0]
        else:
            print("❌ No face detected")
            return False, None
    
    def extract_skin_pixels(self, image: np.ndarray, face_landmarks: object) -> np.ndarray:
        """
        Extract clean skin pixels from face regions
        IMPROVED: Better filtering and region selection
        
        Args:
            image: BGR image from OpenCV
            face_landmarks: MediaPipe face landmarks
            
        Returns:
            Array of RGB skin pixels (n, 3)
        """
        height, width, _ = image.shape
        
        # Convert to RGB for processing
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Get landmark coordinates
        landmarks_points = []
        for landmark in face_landmarks.landmark:
            x = int(landmark.x * width)
            y = int(landmark.y * height)
            # Ensure coordinates are within image bounds
            x = max(0, min(x, width - 1))
            y = max(0, min(y, height - 1))
            landmarks_points.append((x, y))
        
        # Extract pixels from specific regions with better sampling
        skin_pixels = []
        
        # Sample from forehead center
        for idx in self.forehead_center:
            if idx < len(landmarks_points):
                x, y = landmarks_points[idx]
                # Sample a small region around each landmark (3x3)
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < height and 0 <= nx < width:
                            pixel = image_rgb[ny, nx]
                            skin_pixels.append(pixel)
        
        # Sample from left cheek center
        for idx in self.left_cheek_center:
            if idx < len(landmarks_points):
                x, y = landmarks_points[idx]
                # Sample a larger region for cheeks (5x5)
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < height and 0 <= nx < width:
                            pixel = image_rgb[ny, nx]
                            skin_pixels.append(pixel)
        
        # Sample from right cheek center
        for idx in self.right_cheek_center:
            if idx < len(landmarks_points):
                x, y = landmarks_points[idx]
                # Sample a larger region for cheeks (5x5)
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < height and 0 <= nx < width:
                            pixel = image_rgb[ny, nx]
                            skin_pixels.append(pixel)
        
        # Sample from nose bridge
        for idx in self.nose_bridge:
            if idx < len(landmarks_points):
                x, y = landmarks_points[idx]
                # Sample a small region (3x3)
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < height and 0 <= nx < width:
                            pixel = image_rgb[ny, nx]
                            skin_pixels.append(pixel)
        
        skin_pixels = np.array(skin_pixels)
        
        # IMPROVED FILTERING: Remove dark/shadow pixels
        if len(skin_pixels) > 0:
            # Convert to HSV for better filtering
            skin_pixels_hsv = np.array([
                cv2.cvtColor(pixel.reshape(1, 1, 3), cv2.COLOR_RGB2HSV)[0, 0] 
                for pixel in skin_pixels
            ])
            
            # Filter by brightness (V channel in HSV)
            # Keep only pixels with brightness > 40 (removes shadows)
            brightness = skin_pixels_hsv[:, 2]
            bright_enough = brightness > 40
            
            # Filter by saturation (remove very gray/colorless pixels)
            saturation = skin_pixels_hsv[:, 1]
            colorful_enough = saturation > 10
            
            # Combine filters
            good_pixels = bright_enough & colorful_enough
            
            skin_pixels = skin_pixels[good_pixels]
            
            # Additional outlier removal using percentile filtering
            if len(skin_pixels) > 100:
                # Remove darkest 10% and lightest 10%
                brightness_filtered = brightness[good_pixels]
                lower_bound = np.percentile(brightness_filtered, 10)
                upper_bound = np.percentile(brightness_filtered, 90)
                
                final_filter = (brightness_filtered >= lower_bound) & (brightness_filtered <= upper_bound)
                skin_pixels = skin_pixels[final_filter]
        
        print(f"✅ Extracted {len(skin_pixels)} high-quality skin pixels")
        
        return skin_pixels
    
    def visualize_extraction(self, image: np.ndarray, face_landmarks: object, 
                            skin_pixels: np.ndarray, save_path: str = None):
        """
        Visualize the face detection and skin extraction process
        
        Args:
            image: Original BGR image
            face_landmarks: MediaPipe face landmarks
            skin_pixels: Extracted skin pixels
            save_path: Optional path to save visualization
        """
        height, width, _ = image.shape
        
        # Create figure
        fig, axes = plt.subplots(1, 4, figsize=(20, 5))
        
        # Convert to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # 1. Original image with landmarks
        annotated_image = image_rgb.copy()
        
        # Draw all landmarks
        for landmark in face_landmarks.landmark:
            x = int(landmark.x * width)
            y = int(landmark.y * height)
            cv2.circle(annotated_image, (x, y), 1, (0, 255, 0), -1)
        
        axes[0].imshow(annotated_image)
        axes[0].set_title("Face with 468 Landmarks", fontsize=12, fontweight='bold')
        axes[0].axis('off')
        
        # 2. Skin regions highlighted (IMPROVED - only best areas)
        skin_highlight = image_rgb.copy()
        landmarks_points = []
        for landmark in face_landmarks.landmark:
            x = int(landmark.x * width)
            y = int(landmark.y * height)
            landmarks_points.append((x, y))
        
        # Highlight ONLY the good skin regions
        for idx in self.skin_indices:
            if idx < len(landmarks_points):
                cv2.circle(skin_highlight, landmarks_points[idx], 3, (0, 255, 0), -1)
        
        axes[1].imshow(skin_highlight)
        axes[1].set_title("Best Skin Regions (Green)\n(Cheeks + Forehead Center)", fontsize=12, fontweight='bold')
        axes[1].axis('off')
        
        # 3. Excluded regions highlighted
        exclude_highlight = image_rgb.copy()
        for idx in self.exclude_indices:
            if idx < len(landmarks_points):
                cv2.circle(exclude_highlight, landmarks_points[idx], 2, (255, 0, 0), -1)
        
        axes[2].imshow(exclude_highlight)
        axes[2].set_title("Excluded Regions (Red)\n(Eyes, Lips, Eyebrows, Hair)", fontsize=12, fontweight='bold')
        axes[2].axis('off')
        
        # 4. Average skin color
        avg_color = np.mean(skin_pixels, axis=0).astype(int)
        color_swatch = np.ones((height, width, 3), dtype=np.uint8)
        color_swatch[:, :] = avg_color
        
        axes[3].imshow(color_swatch)
        axes[3].set_title(f"Average Skin Color\nRGB({avg_color[0]}, {avg_color[1]}, {avg_color[2]})", 
                         fontsize=12, fontweight='bold')
        axes[3].axis('off')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.close()   # close non-interactive figure to avoid GUI calls from thread
            print(f"✅ Visualization saved to: {save_path}")
        
    
    def process_image(self, image: np.ndarray, visualize: bool = False, 
                     save_path: str = None) -> Optional[np.ndarray]:
        """
        Complete pipeline: detect face and extract skin pixels
        
        Args:
            image: BGR image from OpenCV
            visualize: Whether to show visualization
            save_path: Path to save visualization
            
        Returns:
            Skin pixels array (n, 3) or None if no face detected
        """
        # Detect face
        face_detected, face_landmarks = self.detect_face(image)
        
        if not face_detected:
            return None
        
        # Extract skin pixels
        skin_pixels = self.extract_skin_pixels(image, face_landmarks)
        
        # Visualize if requested
        if visualize:
            self.visualize_extraction(image, face_landmarks, skin_pixels, save_path)
        
        return skin_pixels
    
    def __del__(self):
        """Cleanup"""
        if hasattr(self, 'face_mesh'):
            self.face_mesh.close()


# Test function
if __name__ == "__main__":
    print("\n📸 Testing IMPROVED Face Skin Extractor 📸\n")
    
    # Test with webcam
    print("Opening webcam...")
    print("Press SPACE to capture photo")
    print("Press ESC to exit\n")
    
    cap = cv2.VideoCapture(1)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam")
        exit()
    
    extractor = FaceSkinExtractor()
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error: Could not read frame")
            break
        
        # Display frame
        cv2.imshow('Pink Aura - Press SPACE to capture', frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == 27:  # ESC
            print("Exiting...")
            break
        elif key == 32:  # SPACE
            print("\n📸 Capturing image...")
            
            # Process image
            skin_pixels = extractor.process_image(
                frame, 
                visualize=True,
                save_path='results/face_extraction_improved.png'
            )
            
            if skin_pixels is not None:
                print(f"\n✅ Success! Extracted {len(skin_pixels)} skin pixels")
                avg_color = np.mean(skin_pixels, axis=0).astype(int)
                print(f"   Average color: RGB({avg_color[0]}, {avg_color[1]}, {avg_color[2]})")
                
                # Show histogram of brightness
                import matplotlib.pyplot as plt
                skin_pixels_hsv = np.array([
                    cv2.cvtColor(pixel.reshape(1, 1, 3), cv2.COLOR_RGB2HSV)[0, 0] 
                    for pixel in skin_pixels
                ])
                brightness = skin_pixels_hsv[:, 2]
                
                plt.figure(figsize=(10, 4))
                plt.subplot(1, 2, 1)
                plt.hist(brightness, bins=50, color='blue', alpha=0.7)
                plt.xlabel('Brightness (V in HSV)')
                plt.ylabel('Frequency')
                plt.title('Skin Pixel Brightness Distribution')
                
                plt.subplot(1, 2, 2)
                rgb_avg_per_channel = np.mean(skin_pixels, axis=0)
                plt.bar(['Red', 'Green', 'Blue'], rgb_avg_per_channel, color=['red', 'green', 'blue'])
                plt.ylabel('Average Value')
                plt.title('Average RGB Values')
                plt.tight_layout()
                plt.show()
            else:
                print("\n❌ Failed to extract skin pixels")
            
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n✅ Test complete!")