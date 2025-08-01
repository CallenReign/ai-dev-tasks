#!/usr/bin/env python3
"""
Simple Anime Waifu Generator
Creates a basic anime-style waifu image using PIL/Pillow
"""

from PIL import Image, ImageDraw, ImageFont
import random

def create_anime_waifu():
    """Create a simple anime waifu image"""
    
    # Create a canvas
    width, height = 400, 600
    img = Image.new('RGB', (width, height), color='#FFE4E1')  # Light pink background
    draw = ImageDraw.Draw(img)
    
    # Draw face (circle)
    face_center_x, face_center_y = width // 2, height // 2 - 50
    face_radius = 80
    draw.ellipse([
        face_center_x - face_radius, 
        face_center_y - face_radius,
        face_center_x + face_radius, 
        face_center_y + face_radius
    ], fill='#FDBCB4', outline='#F4A460', width=2)
    
    # Draw eyes
    eye_y = face_center_y - 20
    left_eye_x = face_center_x - 25
    right_eye_x = face_center_x + 25
    
    # Left eye
    draw.ellipse([left_eye_x - 15, eye_y - 10, left_eye_x + 15, eye_y + 10], 
                fill='white', outline='black', width=2)
    draw.ellipse([left_eye_x - 8, eye_y - 5, left_eye_x + 8, eye_y + 5], 
                fill='#4169E1')  # Blue iris
    draw.ellipse([left_eye_x - 3, eye_y - 2, left_eye_x + 3, eye_y + 2], 
                fill='black')  # Pupil
    
    # Right eye
    draw.ellipse([right_eye_x - 15, eye_y - 10, right_eye_x + 15, eye_y + 10], 
                fill='white', outline='black', width=2)
    draw.ellipse([right_eye_x - 8, eye_y - 5, right_eye_x + 8, eye_y + 5], 
                fill='#4169E1')  # Blue iris
    draw.ellipse([right_eye_x - 3, eye_y - 2, right_eye_x + 3, eye_y + 2], 
                fill='black')  # Pupil
    
    # Draw nose (small line)
    nose_y = face_center_y + 5
    draw.line([face_center_x, nose_y, face_center_x, nose_y + 5], 
              fill='#CD853F', width=2)
    
    # Draw mouth (small curve)
    mouth_y = face_center_y + 25
    draw.arc([face_center_x - 10, mouth_y - 5, face_center_x + 10, mouth_y + 5], 
             start=0, end=180, fill='#FF69B4', width=3)
    
    # Draw hair (top part)
    hair_points = [
        (face_center_x - 90, face_center_y - 80),
        (face_center_x - 60, face_center_y - 120),
        (face_center_x - 20, face_center_y - 110),
        (face_center_x + 20, face_center_y - 115),
        (face_center_x + 60, face_center_y - 120),
        (face_center_x + 90, face_center_y - 80),
        (face_center_x + 70, face_center_y - 40),
        (face_center_x - 70, face_center_y - 40)
    ]
    draw.polygon(hair_points, fill='#DDA0DD', outline='#9370DB', width=2)
    
    # Draw hair bangs
    bang_points = [
        (face_center_x - 50, face_center_y - 70),
        (face_center_x - 30, face_center_y - 90),
        (face_center_x - 10, face_center_y - 85),
        (face_center_x + 10, face_center_y - 90),
        (face_center_x + 30, face_center_y - 85),
        (face_center_x + 50, face_center_y - 70),
        (face_center_x + 30, face_center_y - 60),
        (face_center_x - 30, face_center_y - 60)
    ]
    draw.polygon(bang_points, fill='#DDA0DD', outline='#9370DB', width=1)
    
    # Draw body (simple dress)
    body_top_y = face_center_y + face_radius + 10
    body_width = 120
    body_height = 200
    
    # Dress top
    draw.rectangle([
        face_center_x - body_width//2, body_top_y,
        face_center_x + body_width//2, body_top_y + body_height//2
    ], fill='#FF69B4', outline='#FF1493', width=2)
    
    # Dress bottom (flared)
    dress_bottom_points = [
        (face_center_x - body_width//2, body_top_y + body_height//2),
        (face_center_x + body_width//2, body_top_y + body_height//2),
        (face_center_x + body_width//2 + 40, body_top_y + body_height),
        (face_center_x - body_width//2 - 40, body_top_y + body_height)
    ]
    draw.polygon(dress_bottom_points, fill='#FF69B4', outline='#FF1493', width=2)
    
    # Add some decorative elements
    # Hair accessory (bow)
    bow_x, bow_y = face_center_x + 40, face_center_y - 60
    draw.ellipse([bow_x - 10, bow_y - 5, bow_x + 10, bow_y + 5], 
                fill='#FFD700', outline='#FFA500', width=2)
    draw.ellipse([bow_x - 5, bow_y - 2, bow_x + 5, bow_y + 2], 
                fill='#FF6347')
    
    # Blush marks
    draw.ellipse([face_center_x - 40, face_center_y + 10, face_center_x - 25, face_center_y + 20], 
                fill='#FFB6C1')
    draw.ellipse([face_center_x + 25, face_center_y + 10, face_center_x + 40, face_center_y + 20], 
                fill='#FFB6C1')
    
    # Add sparkles around the character
    sparkle_positions = [
        (50, 100), (350, 120), (80, 200), (320, 180),
        (60, 300), (340, 320), (100, 450), (300, 480)
    ]
    
    for x, y in sparkle_positions:
        # Draw small stars
        star_size = 8
        draw.polygon([
            (x, y - star_size),
            (x + star_size//3, y - star_size//3),
            (x + star_size, y),
            (x + star_size//3, y + star_size//3),
            (x, y + star_size),
            (x - star_size//3, y + star_size//3),
            (x - star_size, y),
            (x - star_size//3, y - star_size//3)
        ], fill='#FFD700', outline='#FFA500')
    
    return img

def main():
    """Main function"""
    print("🎨 Creating anime waifu image...")
    
    try:
        # Generate the image
        img = create_anime_waifu()
        
        # Save as PNG
        filename = "anime_waifu_simple.png"
        img.save(filename, "PNG")
        
        print(f"✅ Anime waifu image saved as: {filename}")
        print("📍 Image specifications:")
        print("   - Format: PNG")
        print("   - Resolution: 400x600 pixels")
        print("   - Style: Simple anime art")
        print("   - Features: Cute face, purple hair, pink dress, golden accessories")
        
    except Exception as e:
        print(f"❌ Error creating image: {str(e)}")
        print("💡 Make sure you have Pillow installed: pip install Pillow")

if __name__ == "__main__":
    main()