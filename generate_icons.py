"""
Generate PWA Icons for the Resume AI App
Run this script to create icon-192.png and icon-512.png
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("⚠️  PIL/Pillow not installed. Install it with: pip install Pillow")

def create_icon(size, filename):
    """Create a simple icon with AI text"""
    # Create image with gradient background
    img = Image.new('RGB', (size, size), color='#4CAF50')
    draw = ImageDraw.Draw(img)
    
    # Draw a circle background
    circle_margin = size // 10
    draw.ellipse(
        [circle_margin, circle_margin, size - circle_margin, size - circle_margin],
        fill='#2E7D32',
        outline='#1B5E20',
        width=size // 50
    )
    
    # Try to use a nice font, fallback to default
    try:
        font_size = size // 3
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        # Fallback to default font
        font = ImageFont.load_default()
    
    # Draw text "AI" in the center
    text = "AI"
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center the text
    x = (size - text_width) // 2
    y = (size - text_height) // 2 - bbox[1]
    
    # Draw text with shadow
    shadow_offset = size // 50
    draw.text((x + shadow_offset, y + shadow_offset), text, fill='#000000', font=font)
    draw.text((x, y), text, fill='#FFFFFF', font=font)
    
    # Add subtitle
    try:
        small_font_size = size // 12
        small_font = ImageFont.truetype("arial.ttf", small_font_size)
    except:
        small_font = ImageFont.load_default()
    
    subtitle = "RESUME"
    bbox = draw.textbbox((0, 0), subtitle, font=small_font)
    subtitle_width = bbox[2] - bbox[0]
    sx = (size - subtitle_width) // 2
    sy = y + text_height + size // 15
    draw.text((sx, sy), subtitle, fill='#FFFFFF', font=small_font)
    
    # Save the image
    img.save(filename, 'PNG')
    print(f"✅ Created {filename} ({size}x{size})")

if __name__ == "__main__":
    if not PIL_AVAILABLE:
        print("\n📦 To generate icons, install Pillow:")
        print("   pip install Pillow")
        print("\n   Then run this script again:")
        print("   python generate_icons.py")
        print("\n⚠️  Or create icons manually:")
        print("   1. Create 192x192 and 512x512 PNG images")
        print("   2. Use green background (#4CAF50)")
        print("   3. Add 'AI' text in white")
        print("   4. Save as icon-192.png and icon-512.png in static/")
    else:
        print("\n🎨 Generating PWA icons...")
        import os
        
        # Create static directory if it doesn't exist
        if not os.path.exists('static'):
            os.makedirs('static')
        
        # Generate icons
        create_icon(192, 'static/icon-192.png')
        create_icon(512, 'static/icon-512.png')
        
        print("\n✅ Icons generated successfully!")
        print("📱 Your app is now ready to be installed on phones!")
        print("\n💡 Next steps:")
        print("   1. Deploy your app to the cloud (see MOBILE_DEPLOYMENT_GUIDE.md)")
        print("   2. Visit your app URL on a phone")
        print("   3. Click 'Install' or 'Add to Home Screen'")
