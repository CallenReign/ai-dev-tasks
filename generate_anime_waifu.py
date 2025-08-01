#!/usr/bin/env python3
"""
Anime Waifu Generator
Generates a PNG image of an anime waifu using Stable Diffusion
"""

import torch
from diffusers import StableDiffusionPipeline
import os
from datetime import datetime

def generate_anime_waifu():
    """Generate an anime waifu image using Stable Diffusion"""
    
    print("🎨 Initializing Anime Waifu Generator...")
    
    # Check if CUDA is available
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    # Load the Stable Diffusion pipeline optimized for anime
    model_id = "runwayml/stable-diffusion-v1-5"
    
    print("📥 Loading Stable Diffusion model...")
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        safety_checker=None,
        requires_safety_checker=False
    )
    pipe = pipe.to(device)
    
    # Optimize for memory if using CPU
    if device == "cpu":
        pipe.enable_attention_slicing()
    
    # Detailed prompt for anime waifu
    prompt = """
    masterpiece, best quality, ultra detailed, beautiful anime girl, waifu, 
    long flowing hair, large expressive eyes, cute face, kawaii, 
    elegant dress, soft lighting, pastel colors, anime art style, 
    detailed background, cherry blossoms, spring scenery, 
    high resolution, professional artwork, digital art
    """
    
    negative_prompt = """
    low quality, blurry, pixelated, ugly, distorted, 
    bad anatomy, extra limbs, deformed, watermark, 
    signature, text, low resolution, worst quality
    """
    
    print("🎭 Generating anime waifu image...")
    
    # Generate the image
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=50,
        guidance_scale=7.5,
        width=512,
        height=768,
        num_images_per_prompt=1
    ).images[0]
    
    # Create output filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"anime_waifu_{timestamp}.png"
    
    # Save the image
    image.save(filename)
    print(f"✅ Anime waifu image saved as: {filename}")
    
    return filename

def main():
    """Main function"""
    try:
        filename = generate_anime_waifu()
        print(f"\n🎉 Success! Your anime waifu has been generated and saved as '{filename}'")
        print("📍 Image specifications:")
        print("   - Format: PNG")
        print("   - Resolution: 512x768 pixels")
        print("   - Style: High-quality anime art")
        
    except Exception as e:
        print(f"❌ Error generating image: {str(e)}")
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure you have enough disk space")
        print("2. Check your internet connection for model download")
        print("3. Install required dependencies with: pip install -r requirements.txt")

if __name__ == "__main__":
    main()