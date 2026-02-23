# Bella Vista - Premium Real Estate Website

## 🏡 Overview

A cinematic, luxury-focused one-page website for the Bella Vista residential development. Replicates the premium aesthetic and interaction patterns of high-end architectural presentation websites with smooth animations, elegant transitions, and a sophisticated user experience.

## ✨ Features

### Visual Design
- **Minimalist Luxury Aesthetic**: Clean lines, large spacing, elegant typography
- **Cinematic Layout**: Full-screen sections with immersive video backgrounds
- **Premium Color Palette**: Deep teal primary with warm sand/gold accents
- **Thin Fonts**: Lightweight typography for modern sophistication

### Sections

1. **Full-Screen Loader**: Elegant intro with project tagline
2. **Hero Section**: Cinematic video background with audio controls and skip functionality
3. **Sticky Navbar**: Transparent with blur effect, smooth scroll navigation
4. **Concepto**: Split layout introducing the development philosophy
5. **Ubicación**: Interactive embedded map with location details
6. **Arquitectura**: Dynamic house type selector with changing visuals
7. **Amenidades**: Video showcase with elegant icon grid
8. **Estilo de Vida**: Lifestyle imagery and description
9. **Precios**: Luxury pricing cards (no traditional tables)
10. **Galería**: Grid layout with lightbox functionality
11. **Contacto**: Minimal form with floating labels
12. **Footer**: Three-column layout with contact info and social links

### Interactions

- ✓ Smooth scroll navigation
- ✓ Scroll-triggered reveal animations
- ✓ Interactive architecture card switching
- ✓ Lightbox gallery with keyboard navigation
- ✓ Video background with sound toggle
- ✓ Floating "Agendar Visita" button
- ✓ Mobile-responsive menu
- ✓ Form validation and success feedback

## 📁 Project Structure

```
bella-vista/
├── index.html              # Main HTML structure
├── css/
│   └── styles.css          # Complete styling system
├── js/
│   └── script.js           # All interactions and animations
├── assets/
│   ├── images/             # Project images (placeholder references)
│   │   ├── concepto.jpg
│   │   ├── arquitectura-main.jpg
│   │   ├── arquitectura-tipob.jpg
│   │   ├── arquitectura-tipoc.jpg
│   │   ├── lifestyle.jpg
│   │   └── gallery-1.jpg through gallery-6.jpg
│   └── videos/             # Project videos (placeholder references)
│       ├── hero-video.mp4
│       └── amenidades.mp4
└── README.md               # This file
```

## 🚀 Quick Start

### 1. Add Your Assets

Place your Bella Vista project media in the appropriate folders:

**Images needed:**
- `assets/images/concepto.jpg` - Main concept image
- `assets/images/arquitectura-main.jpg` - Default architecture view (Casa Tipo A)
- `assets/images/arquitectura-tipob.jpg` - Casa Tipo B
- `assets/images/arquitectura-tipoc.jpg` - Casa Tipo C
- `assets/images/lifestyle.jpg` - Lifestyle section image
- `assets/images/gallery-1.jpg` through `gallery-6.jpg` - Gallery images

**Videos needed:**
- `assets/videos/hero-video.mp4` - Main hero background video
- `assets/videos/amenidades.mp4` - Amenidades section video

### 2. Launch the Website

Simply open `index.html` in a modern web browser, or serve it with a local server:

```bash
# Using Python
python -m http.server 8000

# Using Node.js (http-server)
npx http-server

# Using PHP
php -S localhost:8000
```

Then navigate to `http://localhost:8000`

### 3. Customize Content

**Update Pricing:**
Edit the prices in `index.html` under the `#precios` section.

**Modify Contact Information:**
Update footer details in the `<footer>` section of `index.html`.

**Change Map Location:**
Replace the Google Maps embed URL in the `#ubicacion` section with your actual location.

**Adjust Colors:**
Modify CSS variables in `css/styles.css`:
```css
:root {
    --color-primary: #0a2e2e;     /* Deep teal */
    --color-accent: #c9a866;      /* Warm gold */
    --color-dark: #0d1117;
    /* ... */
}
```

## 🎨 Design System

### Color Palette
- **Primary**: `#0a2e2e` - Deep teal (backgrounds, headers)
- **Accent**: `#c9a866` - Warm sand/gold (CTAs, highlights)
- **Dark**: `#0d1117` - Rich black (text)
- **Gray**: `#8b949e` - Soft gray (body text)
- **Light**: `#ffffff` - Pure white

### Typography
- **Font Stack**: System fonts (Helvetica Neue, Segoe UI, San Francisco)
- **Weights**: 200-400 (thin to regular)
- **H1**: 4rem - 8rem (responsive)
- **H2**: 2rem - 3.5rem (responsive)
- **Body**: 16px base, 1.7 line height

### Spacing System
- **xs**: 0.5rem
- **sm**: 1rem
- **md**: 2rem
- **lg**: 4rem
- **xl**: 6rem
- **xxl**: 8rem

## 📱 Responsive Breakpoints

- **Desktop**: 1024px+
- **Tablet**: 768px - 1023px
- **Mobile**: < 768px
- **Small Mobile**: < 480px

## 🔧 Backend Integration

### Contact Form

The contact form is currently configured to simulate submission. To connect to a backend:

1. Update the API endpoint in `js/script.js`:

```javascript
const response = await fetch('/api/contact', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify(formData)
});
```

2. Expected form data structure:
```json
{
    "name": "string",
    "email": "string",
    "phone": "string",
    "message": "string"
}
```

## 🌐 Browser Support

- ✓ Chrome/Edge (latest 2 versions)
- ✓ Firefox (latest 2 versions)
- ✓ Safari (latest 2 versions)
- ✓ iOS Safari (iOS 13+)
- ✓ Chrome Mobile (Android 8+)

## ⚡ Performance Features

- Lazy loading for images
- Debounced scroll handlers
- Intersection Observer for reveal animations
- Optimized video playback
- Minimal JavaScript dependencies
- CSS transitions over JavaScript animations

## 🎯 SEO Optimization

- Semantic HTML5 structure
- Proper heading hierarchy (H1-H3)
- Meta descriptions and keywords
- Alt attributes for all images
- Accessible form labels
- ARIA labels for interactive elements

## 📝 License

© 2026 Bella Vista. All rights reserved.

## 🤝 Support

For questions or customization requests, contact the development team.

---

**Built with pure HTML, CSS, and Vanilla JavaScript** - No frameworks, no dependencies, maximum performance.
