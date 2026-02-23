# Bella Vista - Premium Real Estate Website

A cinematic, luxury real estate one-page website inspired by high-end architectural presentation sites like seren.bo.

## 🎨 Design Features

- **Minimalist Luxury**: Clean, elegant design with large spacing
- **Cinematic Layout**: Full-screen video backgrounds and editorial-style sections
- **Smooth Animations**: Subtle fade/slide transitions with scroll-triggered animations
- **Responsive Design**: Optimized for mobile, tablet, and desktop
- **Premium Typography**: Elegant serif and thin sans-serif font combinations
- **Interactive Elements**: Dynamic architecture showcase, gallery lightbox, and smooth scrolling

## 📁 File Structure

```
bella-vista/
├── index.html          # Main HTML structure
├── styles.css          # All styling and animations
├── script.js           # JavaScript functionality
├── README.md           # This file
└── assets/
    ├── images/
    │   ├── concepto.jpg
    │   ├── arquitectura-main.jpg
    │   ├── arquitectura-espacios.jpg
    │   ├── arquitectura-acabados.jpg
    │   ├── estilo-vida.jpg
    │   └── gallery-1.jpg to gallery-8.jpg
    └── videos/
        ├── hero-video.mp4
        └── amenidades.mp4
```

## 🎯 Key Sections

1. **Full Screen Loader** - Elegant intro with project name and tagline
2. **Cinematic Hero** - Video background with sound controls and skip option
3. **Sticky Navbar** - Transparent with blur effect, smooth scroll navigation
4. **Concepto** - Split layout with image and descriptive text
5. **Ubicación** - Embedded map with location details
6. **Arquitectura** - Interactive cards that change main display image
7. **Amenidades** - Icon grid with video showcase
8. **Estilo de Vida** - Editorial-style split section
9. **Precios** - Luxury pricing cards (no tables)
10. **Galería** - Grid layout with lightbox functionality
11. **Contacto** - Minimal form with validation
12. **Footer** - Three-column layout with contact info

## 🚀 Quick Start

### Option 1: Direct Deployment

Simply upload all files to your web server maintaining the folder structure:

```bash
# Upload via FTP/SFTP to your hosting
- index.html (root)
- styles.css (root)
- script.js (root)
- assets/ (folder with all images and videos)
```

### Option 2: Local Development

1. Clone or download the project
2. Add your images and videos to the `assets/` folders
3. Open `index.html` in a web browser
4. For best results, use a local server:

```bash
# Python 3
python -m http.server 8000

# Node.js (with http-server)
npx http-server

# PHP
php -S localhost:8000
```

Then visit: `http://localhost:8000`

## 📷 Required Assets

### Images (recommended size: 1920x1080 or higher)

Place in `assets/images/`:
- `concepto.jpg` - Main concept/vision image
- `arquitectura-main.jpg` - Main architecture showcase
- `arquitectura-espacios.jpg` - Common areas image
- `arquitectura-acabados.jpg` - Premium finishes image
- `estilo-vida.jpg` - Lifestyle section image
- `gallery-1.jpg` through `gallery-8.jpg` - Gallery images

### Videos (recommended: 1920x1080, MP4 format, H.264 codec)

Place in `assets/videos/`:
- `hero-video.mp4` - Main hero background video (30-60 seconds)
- `amenidades.mp4` - Amenities showcase video (optional)

## 🛠 Customization Guide

### Colors

Edit CSS variables in `styles.css`:

```css
:root {
    --primary-dark: #0a2e36;      /* Dark teal background */
    --accent-gold: #c9a871;        /* Gold accent color */
    --accent-sand: #d4b896;        /* Sand accent color */
}
```

### Typography

Current fonts (Google Fonts):
- **Headings**: Cormorant Garamond (serif)
- **Body**: Montserrat (sans-serif)

To change fonts, update the Google Fonts link in `index.html` and CSS variables.

### Content

All content is editable directly in `index.html`:
- Section titles and descriptions
- Pricing information
- Contact details
- Feature lists

### Interactive Arquitectura Section

To add more architecture types, edit in `index.html`:

```html
<div class="arq-card" data-type="your-type">
    <!-- Your content -->
</div>
```

And add corresponding image in `script.js`:

```javascript
const images = {
    residencia: 'assets/images/arquitectura-main.jpg',
    your-type: 'assets/images/your-image.jpg'
};
```

## 🔌 Backend Integration

### Contact Form

The form is ready for backend integration. Replace the placeholder in `script.js`:

```javascript
// Replace this section in initContactForm()
const response = await fetch('/api/contact', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(formData)
});
```

### Example Backend Endpoint (Node.js/Express)

```javascript
app.post('/api/contact', async (req, res) => {
    const { name, email, phone, message } = req.body;
    
    // Send email, save to database, etc.
    // Example with nodemailer:
    await sendEmail({
        to: 'info@bellavista.com',
        subject: 'New Contact Form Submission',
        text: `Name: ${name}\nEmail: ${email}\nPhone: ${phone}\nMessage: ${message}`
    });
    
    res.json({ success: true });
});
```

## 📱 Mobile Optimization

The website is fully responsive with breakpoints at:
- **Desktop**: > 1024px
- **Tablet**: 768px - 1024px
- **Mobile**: < 768px

Mobile menu automatically activates on smaller screens.

## ⚡ Performance Tips

1. **Optimize Images**:
   - Use WebP format when possible
   - Compress images (recommended: TinyPNG, ImageOptim)
   - Maximum size: 200-300KB per image

2. **Optimize Videos**:
   - Compress to H.264 codec
   - Use video compression tools (HandBrake)
   - Consider different sizes for mobile vs desktop

3. **Enable Caching**:
   Add to `.htaccess` (Apache):
   ```apache
   <IfModule mod_expires.c>
       ExpiresActive On
       ExpiresByType image/jpeg "access plus 1 year"
       ExpiresByType image/png "access plus 1 year"
       ExpiresByType video/mp4 "access plus 1 year"
       ExpiresByType text/css "access plus 1 month"
       ExpiresByType application/javascript "access plus 1 month"
   </IfModule>
   ```

4. **Use CDN**: Deploy static assets to a CDN for faster global delivery

## 🎬 Video Autoplay

Modern browsers restrict video autoplay. To ensure it works:
- Videos must be muted by default (`muted` attribute)
- Use `playsinline` attribute for mobile
- Include both attributes: `autoplay muted loop playsinline`

If autoplay fails, users can use the "Activar Sonido" button to start playback.

## 🌐 SEO Optimization

Already implemented:
- ✅ Semantic HTML5 structure
- ✅ Proper heading hierarchy (H1, H2, H3)
- ✅ Meta description
- ✅ Alt attributes on all images
- ✅ Descriptive link text

Additional recommendations:
1. Add Open Graph meta tags for social sharing
2. Create `sitemap.xml`
3. Add `robots.txt`
4. Implement structured data (JSON-LD)
5. Add Google Analytics

### Example Open Graph Tags

Add to `<head>` in `index.html`:

```html
<meta property="og:title" content="Bella Vista - Vive la comodidad que mereces">
<meta property="og:description" content="Proyecto inmobiliario premium con diseño arquitectónico excepcional">
<meta property="og:image" content="https://yoursite.com/assets/images/og-image.jpg">
<meta property="og:url" content="https://yoursite.com">
<meta property="og:type" content="website">
```

## 🔧 Browser Support

- ✅ Chrome/Edge (latest 2 versions)
- ✅ Firefox (latest 2 versions)
- ✅ Safari (latest 2 versions)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

Uses modern features:
- CSS Grid
- CSS Custom Properties
- Intersection Observer API
- ES6 JavaScript

For older browser support, consider adding polyfills.

## 📝 License

This is a custom real estate website template. Modify and use as needed for your project.

## 🆘 Troubleshooting

### Video not playing
- Check video file path in `index.html`
- Ensure video is in MP4 H.264 format
- Verify video file size (keep under 10MB for web)
- Check browser console for errors

### Images not loading
- Verify file paths match exactly (case-sensitive)
- Check file extensions (.jpg vs .jpeg)
- Ensure images are in `assets/images/` folder
- Check browser console for 404 errors

### Smooth scroll not working
- Some browsers may have smooth scroll disabled
- Falls back to instant scroll automatically
- JavaScript handles smooth scrolling for nav links

### Form not submitting
- Check browser console for errors
- Implement backend endpoint (currently placeholder)
- Verify CORS settings if API is on different domain

## 📞 Support

For questions or customization help:
- Email: info@bellavista.com
- Review code comments in files
- Check browser developer console for errors

---

**Built with:** Pure HTML, CSS, and Vanilla JavaScript
**No dependencies** - No frameworks, no libraries
**Ready to deploy** - Upload and go!
