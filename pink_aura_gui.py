"""
Pink Aura - Cherry Blossom GUI (FIXED ValueError)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
from datetime import datetime
import os
import threading
import random

from face_skin_extractor import FaceSkinExtractor
from skin_tone_classifier import SkinToneAnalyzer
from color_recommender import ColorRecommender
from dress_palette_generator import DressPaletteGenerator


class CherryBlossom:
    def __init__(self, canvas_width, canvas_height):
        self.x = random.randint(0, canvas_width)
        self.y = random.randint(-50, 0)
        self.speed = random.uniform(1, 3)
        self.swing = random.uniform(-1, 1)
        self.size = random.randint(8, 15)
        self.canvas_height = canvas_height
        self.canvas_width = canvas_width
    
    def update(self):
        self.y += self.speed
        self.x += self.swing
        if self.y > self.canvas_height:
            self.y = -20
            self.x = random.randint(0, self.canvas_width)


class PinkAuraGUIApp:
    
    def __init__(self, root):
        self.root = root
        self.root.title("🌸 Pink Aura - Beauty Analysis System")
        
        # Set window size
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        win_w = min(1400, int(screen_w * 0.85))
        win_h = min(900, int(screen_h * 0.85))
        x = (screen_w - win_w) // 2
        y = (screen_h - win_h) // 2
        
        self.root.geometry(f"{win_w}x{win_h}+{x}+{y}")
        self.root.configure(bg='#FFF0F5')
        
        # Colors
        self.colors = {
            'primary': '#FF69B4',
            'secondary': '#FFB6C1',
            'accent': '#FF1493',
            'bg': '#FFF0F5',
            'panel': '#FFFFFF',
            'text': '#4A4A4A',
        }
        
        # Initialize backend
        print("🌸 Initializing...")
        self.face_extractor = FaceSkinExtractor()
        self.skin_analyzer = SkinToneAnalyzer()
        self.color_recommender = ColorRecommender()
        self.dress_generator = DressPaletteGenerator()
        os.makedirs('results', exist_ok=True)
        print("✅ Ready!\n")
        
        # Variables
        self.captured_image = None  # Will be numpy array or None
        self.camera_active = False
        self.cap = None
        self.current_results = None
        self.petals = []
        self.animation_running = False
        
        self.create_ui()
        self.start_animation()
    
    def create_ui(self):
        """Create UI"""
        
        # Background
        self.bg_canvas = tk.Canvas(self.root, bg='#FFF0F5', highlightthickness=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        
        for _ in range(20):
            self.petals.append(CherryBlossom(1400, 900))
        
        # Header
        header = tk.Frame(self.root, bg=self.colors['accent'], height=80)
        header.pack(side='top', fill='x')
        
        tk.Label(header, text="🌸 PINK AURA 🌸", font=('Arial', 28, 'bold'),
                bg=self.colors['accent'], fg='white').pack(pady=15)
        
        # Main area
        main = tk.Frame(self.root, bg=self.colors['bg'])
        main.pack(side='top', fill='both', expand=True, padx=15, pady=15)
        
        # ========== LEFT PANEL ==========
        left = tk.Frame(main, bg=self.colors['panel'], width=450, relief='ridge', bd=3)
        left.pack(side='left', fill='both', padx=(0, 8))
        left.pack_propagate(False)
        
        # Name
        tk.Label(left, text="👤 Your Name:", font=('Arial', 12, 'bold'),
                bg=self.colors['panel'], fg=self.colors['text']).pack(anchor='w', padx=15, pady=(15, 5))
        
        self.name_entry = tk.Entry(left, font=('Arial', 12), relief='solid', bd=2)
        self.name_entry.pack(fill='x', padx=15, pady=(0, 12), ipady=6)
        
        # Camera
        tk.Label(left, text="📸 Camera:", font=('Arial', 12, 'bold'),
                bg=self.colors['panel'], fg=self.colors['text']).pack(anchor='w', padx=15, pady=(5, 5))
        
        vid_frame = tk.Frame(left, bg='#E8E8E8', relief='solid', bd=2, width=420, height=300)
        vid_frame.pack(padx=15, pady=(0, 10))
        vid_frame.pack_propagate(False)
        
        self.video_label = tk.Label(vid_frame, text="🌸\nClick Start Camera\n🌸",
                                    font=('Arial', 12), bg='#E8E8E8', fg='#666')
        self.video_label.pack(fill='both', expand=True)
        
        # Camera buttons
        btn_frame = tk.Frame(left, bg=self.colors['panel'])
        btn_frame.pack(fill='x', padx=15, pady=(0, 12))
        
        self.start_btn = tk.Button(btn_frame, text="▶ Start", font=('Arial', 9, 'bold'),
                                   bg='#90EE90', fg='white', bd=2, relief='raised',
                                   command=self.start_camera)
        self.start_btn.pack(side='left', expand=True, fill='x', padx=(0, 3), ipady=8)
        
        self.capture_btn = tk.Button(btn_frame, text="📸 Capture", font=('Arial', 9, 'bold'),
                                     bg='#87CEEB', fg='white', bd=2, relief='raised',
                                     state='disabled', command=self.capture_photo)
        self.capture_btn.pack(side='left', expand=True, fill='x', padx=3, ipady=8)
        
        self.stop_btn = tk.Button(btn_frame, text="⏹ Stop", font=('Arial', 9, 'bold'),
                                  bg='#FFB6C1', fg='white', bd=2, relief='raised',
                                  state='disabled', command=self.stop_camera)
        self.stop_btn.pack(side='left', expand=True, fill='x', padx=(3, 0), ipady=8)
        
        # Separator
        tk.Frame(left, height=1, bg=self.colors['secondary']).pack(fill='x', padx=15, pady=10)
        
        # ANALYZE BUTTON - SIMPLE PACK AT BOTTOM
        self.analyze_btn = tk.Button(
            left,
            text="✨ ANALYZE MY BEAUTY PROFILE ✨",
            font=('Arial', 13, 'bold'),
            bg=self.colors['accent'],
            fg='white',
            relief='raised',
            bd=4,
            state='disabled',
            command=self.analyze_image
        )
        self.analyze_btn.pack(side='bottom', fill='x', padx=15, pady=15, ipady=15)
        
        # ========== RIGHT PANEL ==========
        right = tk.Frame(main, bg=self.colors['panel'], relief='ridge', bd=3)
        right.pack(side='right', fill='both', expand=True)
        
        # Results header
        res_header = tk.Frame(right, bg=self.colors['secondary'], height=45)
        res_header.pack(fill='x')
        res_header.pack_propagate(False)
        
        tk.Label(res_header, text="📊 Analysis Results", font=('Arial', 15, 'bold'),
                bg=self.colors['secondary'], fg=self.colors['text']).pack(pady=10)
        
        # Scrollable results
        canvas = tk.Canvas(right, bg=self.colors['panel'], highlightthickness=0)
        scroll = ttk.Scrollbar(right, orient='vertical', command=canvas.yview)
        
        self.results_frame = tk.Frame(canvas, bg=self.colors['panel'])
        self.results_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=self.results_frame, anchor='nw')
        canvas.configure(yscrollcommand=scroll.set)
        
        canvas.pack(side='left', fill='both', expand=True, padx=12)
        scroll.pack(side='right', fill='y')
        
        # Placeholder
        tk.Label(self.results_frame, text="🌸\n\nResults will appear here\n\n🌸",
                font=('Arial', 12), bg=self.colors['panel'], fg='#999').pack(pady=80)
        
        # Status bar
        self.status_var = tk.StringVar(value="🌸 Welcome! Enter name and start camera 🌸")
        status = tk.Frame(self.root, bg='#2C2C2C', height=40)
        status.pack(side='bottom', fill='x')
        
        tk.Label(status, textvariable=self.status_var, font=('Arial', 9),
                bg='#2C2C2C', fg='white', anchor='w', padx=15).pack(fill='both')
    
    def start_animation(self):
        self.animation_running = True
        self.animate()
    
    def animate(self):
        if not self.animation_running:
            return
        self.bg_canvas.delete("petal")
        for p in self.petals:
            p.update()
            self.bg_canvas.create_oval(p.x-p.size, p.y-p.size//2, p.x+p.size, p.y+p.size//2,
                                      fill='#FFB6C1', outline='#FF69B4', tags="petal")
        self.root.after(50, self.animate)
    
    def start_camera(self):
        if not self.camera_active:
            self.cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
            if not self.cap.isOpened():
                self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not self.cap.isOpened():
                messagebox.showerror("Error", "Cannot open camera")
                return
            
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            for _ in range(5):
                self.cap.read()
            
            self.camera_active = True
            self.start_btn.config(state='disabled', bg='#A9A9A9')
            self.capture_btn.config(state='normal', bg='#87CEEB')
            self.stop_btn.config(state='normal', bg='#FFB6C1')
            self.status_var.set("✅ Camera active")
            self.update_video()
    
    def update_video(self):
        if self.camera_active and self.cap:
            ret, frame = self.cap.read()
            if ret:
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(rgb)
                img = img.resize((416, 296), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image=img)
                self.video_label.config(image=photo, text="")
                self.video_label.image = photo
            self.root.after(10, self.update_video)
    
    def capture_photo(self):
        if self.cap and self.camera_active:
            ret, frame = self.cap.read()
            if ret:
                self.captured_image = frame.copy()
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(rgb)
                img = img.resize((416, 296), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image=img)
                self.video_label.config(image=photo)
                self.video_label.image = photo
                
                self.stop_camera()
                self.analyze_btn.config(state='normal', bg=self.colors['accent'])
                self.status_var.set("✅ Photo captured! Click ANALYZE")
                messagebox.showinfo("Success 🌸", "Photo captured!\n\nClick ANALYZE button below")
    
    def stop_camera(self):
        self.camera_active = False
        if self.cap:
            self.cap.release()
            self.cap = None
        self.start_btn.config(state='normal', bg='#90EE90')
        self.capture_btn.config(state='disabled', bg='#A9A9A9')
        self.stop_btn.config(state='disabled', bg='#A9A9A9')
    
    def analyze_image(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Enter your name")
            return
        
        # FIXED: Proper check for numpy array
        if self.captured_image is None:
            messagebox.showerror("Error", "Capture photo first")
            return
        
        self.analyze_btn.config(state='disabled', bg='#A9A9A9')
        self.status_var.set("🔄 Analyzing...")
        
        for w in self.results_frame.winfo_children():
            w.destroy()
        tk.Label(self.results_frame, text="🌸\n⏳ Analyzing...\n\n🌸",
                font=('Arial', 13), bg=self.colors['panel'], fg=self.colors['primary']).pack(pady=70)
        
        threading.Thread(target=self.run_analysis, args=(name, self.captured_image), daemon=True).start()
    
    def run_analysis(self, name, image):
        try:
            import matplotlib
            matplotlib.use('Agg')
            
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            print("\n" + "="*70)
            print(f"🌸 ANALYZING: {name}")
            print("="*70)
            
            # Step 1
            print("\n1. Face extraction...")
            skin_pixels = self.face_extractor.process_image(
                image, visualize=False, save_path=f'results/{name}_{ts}_face.png'
            )
            
            if skin_pixels is None or len(skin_pixels) < 100:
                self.root.after(0, lambda: self.show_error("Face not detected"))
                return
            
            print(f"✅ {len(skin_pixels)} pixels")
            
            # Step 2
            print("2. Skin analysis...")
            profile = self.skin_analyzer.create_unique_user_profile(skin_pixels, name)
            
            # Step 3
            print("3. Lipstick recommendations...")
            lipstick = self.color_recommender.get_all_recommendations(profile)
            
            # Step 4
            print("4. Dress palette...")
            dress = self.dress_generator.generate_dress_palette(profile)
            
            # Save
            print("5. Saving...")
            self.skin_analyzer.visualize_unique_profile(
                skin_pixels, profile, f'results/{name}_{ts}_skin.png'
            )
            self.dress_generator.visualize_dress_palette(
                dress, f'results/{name}_{ts}_dress.png'
            )
            
            self.current_results = {
                'name': name, 'ts': ts, 'profile': profile,
                'lipstick': lipstick, 'dress': dress
            }
            
            self.root.after(0, self.display_results)
            print("✅ DONE!\n")
            
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
            self.root.after(0, lambda: self.show_error(str(e)))
        finally:
            self.root.after(0, lambda: self.analyze_btn.config(state='normal', bg=self.colors['accent']))
            self.root.after(0, lambda: self.status_var.set("✅ Complete"))
    
    def display_results(self):
        for w in self.results_frame.winfo_children():
            w.destroy()
        
        if not self.current_results:
            return
        
        p = self.current_results['profile']
        l = self.current_results['lipstick']
        d = self.current_results['dress']
        name = self.current_results['name']
        
        # Title
        title = tk.Frame(self.results_frame, bg=self.colors['secondary'], relief='raised', bd=2)
        title.pack(fill='x', padx=12, pady=12)
        tk.Label(title, text=f"🌸 {name}'s Profile 🌸", font=('Arial', 16, 'bold'),
                bg=self.colors['secondary'], fg=self.colors['text']).pack(pady=12)
        
        # Skin
        skin_data = []
        try:
            skin_data.append(f"Tone: {p.get('general_classification', {}).get('category', 'N/A')}")
            skin_data.append(f"Undertone: {p.get('general_classification', {}).get('undertone', 'N/A')}")
            skin_data.append(f"Type: {p.get('detailed_classification', 'N/A')}")
            if 'exact_color' in p and 'ita_angle' in p['exact_color']:
                skin_data.append(f"ITA°: {p['exact_color']['ita_angle']:.1f}°")
            if 'uniqueness' in p and 'score' in p['uniqueness']:
                skin_data.append(f"Unique: {p['uniqueness']['score']:.2f}/1.0")
        except:
            skin_data.append("Analysis completed")
        
        self.add_box("🔍 Skin Analysis", skin_data, '#FFE4E1')
        
        # Lipstick
        try:
            lips = []
            for c in l.get('lipstick_recommendations', {}).get('best_colors', [])[:5]:
                lips.append((c.get('color_name', 'Color'), c.get('hex', '#FFB6C1')))
            if lips:
                self.add_colors("💋 Lipstick Colors", lips, '#FFF0F5')
        except:
            pass
        
        # Dress
        try:
            dresses = []
            for c in d.get('dress_colors', []):
                dresses.append((c.get('name', 'Color'), c.get('hex', '#FFB6C1')))
            if dresses:
                self.add_colors("👗 Dress Colors", dresses, '#FFE4E1')
        except:
            pass
        
        # Tips
        try:
            tips_data = d.get('styling_tips', {})
            if tips_data:
                tips = [
                    f"Best: {tips_data.get('best_colors', 'N/A')}",
                    f"Avoid: {tips_data.get('avoid', 'N/A')}",
                    f"Jewelry: {tips_data.get('jewelry', 'N/A')}"
                ]
                self.add_box("✨ Styling Tips", tips, '#FFF0F5')
        except:
            pass
        
        # Files
        ts = self.current_results['ts']
        files = [f"📄 {name}_{ts}_face.png", f"📄 {name}_{ts}_skin.png", f"📄 {name}_{ts}_dress.png"]
        self.add_box("📁 Files Saved", files, '#FFE4E1')
        
        # Reset button
        tk.Button(self.results_frame, text="🔄 New Analysis", font=('Arial', 11, 'bold'),
                 bg='#90EE90', fg='white', bd=3, relief='raised', padx=25, pady=10,
                 command=self.reset).pack(pady=18)
        
        self.status_var.set(f"✅ Complete for {name}! 🌸")
    
    def add_box(self, title, items, bg):
        f = tk.Frame(self.results_frame, bg=bg, relief='raised', bd=2)
        f.pack(fill='x', padx=12, pady=6)
        
        tk.Label(f, text=title, font=('Arial', 11, 'bold'), bg=bg,
                fg=self.colors['text'], anchor='w').pack(fill='x', padx=12, pady=(10, 6))
        
        for item in items:
            tk.Label(f, text=item, font=('Arial', 9), bg=bg, fg='#555',
                    anchor='w', wraplength=400).pack(fill='x', padx=20, pady=1)
        
        tk.Label(f, bg=bg).pack(pady=6)
    
    def add_colors(self, title, colors, bg):
        f = tk.Frame(self.results_frame, bg=bg, relief='raised', bd=2)
        f.pack(fill='x', padx=12, pady=6)
        
        tk.Label(f, text=title, font=('Arial', 11, 'bold'), bg=bg,
                fg=self.colors['text'], anchor='w').pack(fill='x', padx=12, pady=(10, 6))
        
        for name, hex_val in colors:
            row = tk.Frame(f, bg=bg)
            row.pack(fill='x', padx=20, pady=2)
            
            swatch = tk.Frame(row, bg=hex_val, width=35, height=18, relief='raised', bd=1)
            swatch.pack(side='left', padx=(0, 8))
            swatch.pack_propagate(False)
            
            tk.Label(row, text=f"{name} ({hex_val})", font=('Arial', 9),
                    bg=bg, fg='#555', anchor='w').pack(side='left')
        
        tk.Label(f, bg=bg).pack(pady=6)
    
    def reset(self):
        self.name_entry.delete(0, tk.END)
        self.captured_image = None
        self.analyze_btn.config(state='disabled', bg='#A9A9A9')
        self.video_label.config(image='', text="🌸\nClick Start Camera\n🌸")
        
        for w in self.results_frame.winfo_children():
            w.destroy()
        tk.Label(self.results_frame, text="🌸\n\nResults will appear here\n\n🌸",
                font=('Arial', 12), bg=self.colors['panel'], fg='#999').pack(pady=80)
        
        self.status_var.set("🌸 Ready")
    
    def show_error(self, msg):
        messagebox.showerror("Error 🌸", msg)
        for w in self.results_frame.winfo_children():
            w.destroy()
        tk.Label(self.results_frame, text=f"❌\n\n{msg}",
                font=('Arial', 11), bg=self.colors['panel'], fg='#DC143C').pack(pady=60)
    
    def on_close(self):
        self.animation_running = False
        if self.camera_active:
            self.stop_camera()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = PinkAuraGUIApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()