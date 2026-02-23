# Assets Guide - Bella Vista Website

This guide explains what assets you need to add to complete the Bella Vista website.

## 📁 Directory Structure

```
assets/
├── images/
│   ├── concepto.jpg
│   ├── arquitectura-1.jpg
│   ├── arquitectura-2.jpg
│   ├── arquitectura-3.jpg
│   ├── lifestyle.jpg
│   ├── gallery-1.jpg
│   ├── gallery-2.jpg
│   ├── gallery-3.jpg
│   ├── gallery-4.jpg
│   ├── gallery-5.jpg
│   └── gallery-6.jpg
└── videos/
    └── bella-vista-main.mp4
```

## 🖼️ Image Requirements

### 1. concepto.jpg
- **Purpose**: Main concept/vision section image
- **Recommended Size**: 1200x800px
- **Content**: Architectural render, exterior view, or concept visualization
- **Format**: JPG (optimized for web)

### 2. arquitectura-1.jpg
- **Purpose**: Main architecture section image (Residencia Premium)
- **Recommended Size**: 1200x800px
- **Content**: Exterior view of the property, main facade
- **Format**: JPG (optimized for web)

### 3. arquitectura-2.jpg
- **Purpose**: Interior design showcase
- **Recommended Size**: 1200x800px
- **Content**: Interior spaces, living room, or modern design details
- **Format**: JPG (optimized for web)

### 4. arquitectura-3.jpg
- **Purpose**: Outdoor areas showcase
- **Recommended Size**: 1200x800px
- **Content**: Pool, garden, terrace, or outdoor entertainment areas
- **Format**: JPG (optimized for web)

### 5. lifestyle.jpg
- **Purpose**: Lifestyle section image
- **Recommended Size**: 1200x800px
- **Content**: Family enjoying the property, lifestyle moments
- **Format**: JPG (optimized for web)

### 6. gallery-1.jpg through gallery-6.jpg
- **Purpose**: Gallery section images
- **Recommended Size**: 1000x750px (4:3 aspect ratio)
- **Content**: Various property views:
  - gallery-1.jpg: Exterior view
  - gallery-2.jpg: Living room
  - gallery-3.jpg: Kitchen
  - gallery-4.jpg: Master bedroom
  - gallery-5.jpg: Pool area
  - gallery-6.jpg: BBQ/outdoor area
- **Format**: JPG (optimized for web)

## 🎥 Video Requirements

### bella-vista-main.mp4
- **Purpose**: Hero section background video
- **Recommended Specs**:
  - Resolution: 1920x1080 (Full HD)
  - Duration: 15-30 seconds (looping)
  - Format: MP4 (H.264 codec)
  - Frame Rate: 30fps
  - Bitrate: 5-8 Mbps (optimized for web)
  - File Size: < 10MB (for fast loading)
- **Content**: Cinematic property tour, drone footage, or architectural showcase
- **Audio**: Optional (video starts muted, user can activate)

## 🎨 Image Optimization Tips

1. **Compress Images**: Use tools like TinyPNG, ImageOptim, or Squoosh
2. **Proper Format**: JPG for photos, PNG for graphics with transparency
3. **Responsive Sizes**: Consider creating multiple sizes for different devices
4. **Alt Text**: Already included in HTML for SEO
5. **Lazy Loading**: Can be added if needed for performance

## 📐 Aspect Ratios

- **Split Section Images**: 3:2 or 4:3 (landscape)
- **Gallery Images**: 4:3 (consistent across all gallery items)
- **Hero Video**: 16:9 (widescreen)

## 🔄 Placeholder Images

If you don't have final assets yet, you can use placeholder services:

### Option 1: Unsplash (Free high-quality images)
```
https://source.unsplash.com/1200x800/?architecture,modern,house
```

### Option 2: Placeholder.com
```
https://via.placeholder.com/1200x800/0d3d4d/c9a961?text=Bella+Vista
```

### Option 3: Lorem Picsum
```
https://picsum.photos/1200/800
```

## 📝 Quick Setup with Placeholders

To test the website immediately, you can download placeholder images:

```bash
# Navigate to images directory
cd assets/images

# Download placeholder images (using curl)
curl -o concepto.jpg "https://source.unsplash.com/1200x800/?modern,architecture"
curl -o arquitectura-1.jpg "https://source.unsplash.com/1200x800/?luxury,house"
curl -o arquitectura-2.jpg "https://source.unsplash.com/1200x800/?interior,modern"
curl -o arquitectura-3.jpg "https://source.unsplash.com/1200x800/?pool,luxury"
curl -o lifestyle.jpg "https://source.unsplash.com/1200x800/?family,home"
curl -o gallery-1.jpg "https://source.unsplash.com/1000x750/?house,exterior"
curl -o gallery-2.jpg "https://source.unsplash.com/1000x750/?living,room"
curl -o gallery-3.jpg "https://source.unsplash.com/1000x750/?kitchen,modern"
curl -o gallery-4.jpg "https://source.unsplash.com/1000x750/?bedroom,luxury"
curl -o gallery-5.jpg "https://source.unsplash.com/1000x750/?pool,backyard"
curl -o gallery-6.jpg "https://source.unsplash.com/1000x750/?outdoor,bbq"
```

## 🎬 Video Placeholder

For testing without a video, you can:

1. **Use a stock video**: Download from Pexels, Pixabay, or Coverr
2. **Create a simple video**: Use any video editing software
3. **Temporarily use an image**: Replace `<video>` with `<img>` in hero section

## ✅ Checklist

Before going live, ensure:

- [ ] All images are properly sized and optimized
- [ ] Video is compressed and web-optimized
- [ ] All file names match exactly (case-sensitive)
- [ ] Images have appropriate content for each section
- [ ] Video plays smoothly and loops correctly
- [ ] Total asset size is reasonable (< 50MB recommended)

## 🚀 Performance Tips

1. **Lazy Load Images**: Add `loading="lazy"` to img tags
2. **WebP Format**: Consider converting to WebP for better compression
3. **CDN**: Use a CDN for faster global delivery
4. **Responsive Images**: Use `srcset` for different screen sizes
5. **Video Optimization**: Use tools like HandBrake to compress video

## 📞 Need Help?

If you need assistance with:
- Image editing and optimization
- Video production and editing
- Asset sourcing
- Technical implementation

Contact the development team or refer to the main README.md file.

---

**Remember**: High-quality assets are crucial for a premium real estate website. Invest in professional photography and videography for the best results.
