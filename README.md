# Bella Vista - Premium Real Estate Website

A cinematic, luxury one-page website for the Bella Vista real estate project, inspired by high-end architectural presentation websites like seren.bo.

## 🎨 Design Features

- **Minimalist Luxury Design**: Clean, elegant interface with large spacing and thin typography
- **Cinematic Layout**: Full-screen video hero, smooth transitions, and parallax effects
- **Premium Color Palette**: Deep teal/dark backgrounds with warm gold/sand accents
- **Responsive Design**: Fully optimized for desktop, tablet, and mobile devices

## 📋 Page Structure

### 1. Full Screen Loader
- Centered title: "Bella Vista – Vive la comodidad que mereces"
- Smooth fade transition into hero section

### 2. Hero Section
- Full-screen video background with autoplay
- Centered project name overlay
- Interactive controls: "Activar Sonido" and "Saltar Video"
- Persistent floating "Agendar Visita" button

### 3. Sticky Transparent Navbar
- Blur effect on scroll
- Smooth scroll navigation to all sections
- Responsive mobile menu

### 4. Split Layout Sections
Alternating 50/50 layouts for:
- **Concepto**: Project description and vision
- **Ubicación**: Location details with embedded map
- **Arquitectura**: Interactive cards with property features
- **Estilo de Vida**: Lifestyle presentation

### 5. Arquitectura Interactive Section
- Dynamic image switching on card click
- Property features:
  - 3 dormitorios en suite
  - 320 m² terreno
  - 223 m² construidos
  - Piscina privada
  - Churrasquera integrada
  - Living-comedor conectado a cocina

### 6. Amenidades Section
- Dark teal background
- Icon-based feature presentation
- Hover animations

### 7. Pricing Section
- Luxury dark cards (no traditional tables)
- Three pricing options: Contado, Financiamiento, Preventa
- CTA buttons linking to contact form

### 8. Gallery
- Clean grid layout
- Lightbox functionality with keyboard navigation
- Smooth hover effects

### 9. Contact Section
- Minimal, elegant form design
- Fields: Name, Email, Phone, Message
- Success confirmation message
- Backend-ready structure (POST endpoint placeholder)

### 10. Footer
- Three columns: Contacto, Dirección, Redes Sociales
- Minimal, professional design

## 🛠️ Technical Stack

- **Pure HTML5**: Semantic, SEO-optimized structure
- **CSS3**: Custom properties, Grid, Flexbox, animations
- **Vanilla JavaScript**: No frameworks or dependencies
- **Performance Optimized**: Smooth 60fps animations

## 📁 File Structure

```
bella-vista/
├── index.html          # Main HTML structure
├── styles.css          # All styling and responsive design
├── script.js           # Interactive functionality
├── assets/
│   ├── images/         # Project images
│   │   ├── concepto.jpg
│   │   ├── arquitectura-1.jpg
│   │   ├── arquitectura-2.jpg
│   │   ├── arquitectura-3.jpg
│   │   ├── lifestyle.jpg
│   │   └── gallery-1.jpg to gallery-6.jpg
│   └── videos/
│       └── bella-vista-main.mp4
└── README.md
```

## 🎯 Key Features

### Interactive Elements
- ✅ Video sound toggle
- ✅ Skip video functionality
- ✅ Smooth scroll navigation
- ✅ Interactive architecture cards with image switching
- ✅ Gallery lightbox with keyboard controls (←, →, ESC)
- ✅ Form validation and submission
- ✅ Scroll-triggered fade animations
- ✅ Parallax hero effect
- ✅ Sticky navbar with blur

### Responsive Breakpoints
- Desktop: 1024px+
- Tablet: 768px - 1023px
- Mobile: < 768px

### Animations
- Fade in/up on load
- Smooth scroll behavior
- Hover scale effects
- Parallax scrolling
- Intersection Observer for section reveals

## 🚀 Deployment

### Quick Start
1. Add your images to `assets/images/`
2. Add your video to `assets/videos/bella-vista-main.mp4`
3. Open `index.html` in a browser

### Production Deployment
The website is ready to deploy to any static hosting service:
- Vercel
- Netlify
- GitHub Pages
- AWS S3
- Any web server

### Required Assets

**Images needed:**
- `concepto.jpg` - Main concept/vision image
- `arquitectura-1.jpg` - Exterior/main building
- `arquitectura-2.jpg` - Interior design
- `arquitectura-3.jpg` - Outdoor areas
- `lifestyle.jpg` - Lifestyle/family image
- `gallery-1.jpg` through `gallery-6.jpg` - Gallery images

**Video needed:**
- `bella-vista-main.mp4` - Hero background video (recommended: 1920x1080, H.264, optimized for web)

## 🎨 Customization

### Colors
Edit CSS variables in `styles.css`:
```css
:root {
    --primary-dark: #1a2332;
    --primary-teal: #0d3d4d;
    --accent-gold: #c9a961;
    --accent-sand: #d4af77;
}
```

### Typography
Change font family in `styles.css`:
```css
--font-primary: 'Helvetica Neue', Arial, sans-serif;
```

### Content
All text content is in `index.html` and can be easily modified.

## 📱 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🔧 Backend Integration

The contact form is ready for backend integration. Uncomment and configure the fetch call in `script.js`:

```javascript
await fetch('/api/contact', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify(formData)
});
```

## 📊 SEO Features

- ✅ Semantic HTML5 structure
- ✅ Proper heading hierarchy (H1, H2, H3)
- ✅ Meta descriptions
- ✅ Alt attributes for all images
- ✅ Mobile-friendly design
- ✅ Fast loading times

## 🎬 Cinematic Behavior

The website replicates premium architectural presentation sites with:
- Full-screen immersive hero
- Smooth, butter-like transitions
- Editorial split layouts
- Generous white space
- Thin, elegant typography
- Subtle hover interactions
- Professional color grading

## 📞 Contact Information

Update contact details in the footer section of `index.html`:
- Email: info@bellavista.com
- Phone: +591 123 456 789
- WhatsApp: +591 987 654 321

## 📝 License

This is a custom-built website for the Bella Vista project. All rights reserved.

---

**Built with attention to detail and premium user experience in mind.**

*Vive la comodidad que mereces* 🏡
