# ASSETS GUIDE - Bella Vista Website

## 📋 Complete Asset List & Specifications

This guide details all required images and videos for the Bella Vista website.

---

## 🖼️ IMAGES REQUIRED

### Image Specifications
- **Format**: JPEG or WebP (WebP preferred for better compression)
- **Resolution**: 1920x1080px minimum (Full HD)
- **Aspect Ratio**: 16:9 for most images
- **File Size**: Keep under 300KB each (compress after export)
- **Color Profile**: sRGB

### Image List

#### 1. **concepto.jpg**
- **Location**: `assets/images/concepto.jpg`
- **Usage**: Concepto section - main concept image
- **Content**: Architectural rendering or photo showing the overall concept
- **Size**: 1920x1080px
- **Description**: Beautiful shot of the development, architectural style, or master plan

#### 2. **arquitectura-main.jpg**
- **Location**: `assets/images/arquitectura-main.jpg`
- **Usage**: Arquitectura section - default display
- **Content**: Main residence exterior or floor plan
- **Size**: 1920x1080px
- **Description**: Showcase the primary residence design (default view)

#### 3. **arquitectura-espacios.jpg**
- **Location**: `assets/images/arquitectura-espacios.jpg`
- **Usage**: Arquitectura section - common areas card
- **Content**: Common areas, communal spaces
- **Size**: 1920x1080px
- **Description**: Shows when user clicks "Espacios Comunes" card

#### 4. **arquitectura-acabados.jpg**
- **Location**: `assets/images/arquitectura-acabados.jpg`
- **Usage**: Arquitectura section - premium finishes card
- **Content**: Interior details, finishes, materials
- **Size**: 1920x1080px
- **Description**: Shows when user clicks "Acabados Premium" card

#### 5. **estilo-vida.jpg**
- **Location**: `assets/images/estilo-vida.jpg`
- **Usage**: Estilo de Vida section
- **Content**: Lifestyle shot (family, pool, outdoor living)
- **Size**: 1920x1080px
- **Description**: Emotional connection - people enjoying the space

#### 6-13. **gallery-1.jpg through gallery-8.jpg**
- **Location**: `assets/images/gallery-X.jpg` (where X = 1-8)
- **Usage**: Gallery grid and lightbox
- **Content**: Various property photos
- **Size**: 1920x1080px each
- **Quantity**: 8 images

**Suggested gallery content:**
1. `gallery-1.jpg` - Exterior view / facade
2. `gallery-2.jpg` - Living room / interior
3. `gallery-3.jpg` - Modern kitchen
4. `gallery-4.jpg` - Master bedroom
5. `gallery-5.jpg` - Private pool
6. `gallery-6.jpg` - BBQ / churrasquera area
7. `gallery-7.jpg` - Bathroom suite
8. `gallery-8.jpg` - Night view / twilight shot

---

## 🎬 VIDEOS REQUIRED

### Video Specifications
- **Format**: MP4 (H.264 codec)
- **Resolution**: 1920x1080px (Full HD)
- **Aspect Ratio**: 16:9
- **Frame Rate**: 24-30 fps
- **Bitrate**: 5-8 Mbps
- **Duration**: See below
- **Audio**: Stereo (optional, will be muted by default)

### Video List

#### 1. **hero-video.mp4**
- **Location**: `assets/videos/hero-video.mp4`
- **Usage**: Hero section background
- **Duration**: 30-60 seconds (loops)
- **File Size**: Aim for 5-10MB maximum
- **Content**: Cinematic aerial shot, property walkthrough, or architectural highlights
- **Important**: Must loop seamlessly
- **Tip**: Consider a slow pan/drone shot for cinematic feel

**Recommended content:**
- Aerial drone footage of the property
- Slow pan across facade at golden hour
- Cinematic approach to the development
- Mix of exterior and interior if possible

#### 2. **amenidades.mp4**
- **Location**: `assets/videos/amenidades.mp4`
- **Usage**: Amenidades section showcase
- **Duration**: 20-40 seconds (loops)
- **File Size**: Aim for 3-8MB
- **Content**: Showcase amenities (pool, gym, green areas)
- **Optional**: Can be replaced with images if no video available

---

## 🎨 CONTENT SUGGESTIONS BY IMAGE

### Photography Style Guide

For consistency, follow these guidelines when creating/selecting images:

**Color Palette:**
- Warm, natural lighting
- Golden hour preferred for exteriors
- Clean, bright for interiors
- Maintain consistent color grading

**Composition:**
- Rule of thirds
- Leading lines
- Show scale and space
- Include lifestyle elements (furniture, decor)

**Avoid:**
- Overly saturated colors
- Heavy filters
- Cluttered compositions
- Dark, underexposed shots

---

## 🔧 IMAGE OPTIMIZATION WORKFLOW

### Before Upload:

1. **Resize**: Scale to exactly 1920x1080px
   ```bash
   # Using ImageMagick
   convert input.jpg -resize 1920x1080^ -gravity center -extent 1920x1080 output.jpg
   ```

2. **Compress**: Reduce file size while maintaining quality
   - Online: [TinyPNG](https://tinypng.com/), [Squoosh](https://squoosh.app/)
   - CLI: ImageOptim, jpegoptim
   ```bash
   # Using jpegoptim
   jpegoptim --max=85 --strip-all *.jpg
   ```

3. **Convert to WebP** (optional but recommended):
   ```bash
   # Using cwebp
   cwebp -q 85 input.jpg -o output.webp
   ```

### Video Optimization:

Using **HandBrake** or **FFmpeg**:

```bash
# FFmpeg example - compress hero video
ffmpeg -i input.mp4 -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 128k -vf scale=1920:1080 hero-video.mp4

# For seamless loop, ensure even number of frames
ffmpeg -i input.mp4 -vf "scale=1920:1080,fps=30" -c:v libx264 -crf 23 -c:a aac -b:a 128k hero-video.mp4
```

**HandBrake Settings:**
- Format: MP4
- Video Codec: H.264
- Quality: RF 23-25
- Framerate: 30fps constant
- Audio: AAC, 128kbps

---

## 📦 PLACEHOLDER ASSETS

If you don't have final assets yet, you can use:

### Free Stock Resources:

**Images:**
- [Unsplash](https://unsplash.com/) - Search: "modern house", "luxury interior"
- [Pexels](https://pexels.com/) - Architecture and real estate
- [Pixabay](https://pixabay.com/) - Free high-quality images

**Videos:**
- [Pexels Videos](https://pexels.com/videos/)
- [Pixabay Videos](https://pixabay.com/videos/)
- Search: "real estate", "modern home", "architecture"

### Temporary Placeholder Code:

To show placeholders until real assets arrive, images will show alt text or you can use services like:

```html
<!-- Placeholder example -->
<img src="https://via.placeholder.com/1920x1080/0a2e36/c9a871?text=Bella+Vista" alt="Coming Soon">
```

---

## ✅ ASSET CHECKLIST

Before going live, verify:

- [ ] All 5 main images present in `assets/images/`
- [ ] All 8 gallery images present
- [ ] Hero video in `assets/videos/`
- [ ] Amenidades video (optional)
- [ ] All images optimized (under 300KB)
- [ ] Videos optimized (under 10MB each)
- [ ] All images have correct aspect ratio (16:9)
- [ ] Videos loop seamlessly
- [ ] Alt text updated in HTML for each image
- [ ] Test on slow connection (3G simulation)

---

## 🚀 DEPLOYMENT CHECKLIST

Final steps before deployment:

1. **Verify all file paths** - Check that paths in HTML match actual file locations
2. **Test locally** - Open index.html and verify all assets load
3. **Check file sizes** - Total assets should be under 50MB
4. **Browser testing** - Test in Chrome, Safari, Firefox, mobile
5. **Compress assets** - One final compression pass
6. **Upload to server** - Maintain exact folder structure

---

## 📞 NEED HELP?

If you need custom images or videos created:
- Professional photography/videography services
- 3D architectural renderings
- Drone footage services
- Virtual staging for interiors

---

**Last Updated**: 2024
**Status**: Ready for asset integration
