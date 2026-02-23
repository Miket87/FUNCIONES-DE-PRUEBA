// ============================================
// LOADER
// ============================================
window.addEventListener('load', () => {
    const loader = document.getElementById('loader');
    setTimeout(() => {
        loader.classList.add('hidden');
        setTimeout(() => {
            loader.style.display = 'none';
        }, 800);
    }, 1500);
});

// ============================================
// NAVBAR SCROLL BEHAVIOR
// ============================================
const navbar = document.getElementById('navbar');
let lastScroll = 0;

window.addEventListener('scroll', () => {
    const currentScroll = window.pageYOffset;
    
    if (currentScroll > 100) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
    
    lastScroll = currentScroll;
});

// Smooth scroll for navigation links
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        const targetId = link.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        
        if (targetSection) {
            const offsetTop = targetSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// ============================================
// HERO VIDEO CONTROLS
// ============================================
const heroVideo = document.getElementById('hero-video');
const soundToggle = document.getElementById('sound-toggle');
const skipVideo = document.getElementById('skip-video');
let isMuted = true;

// Sound toggle
if (soundToggle) {
    soundToggle.addEventListener('click', () => {
        if (isMuted) {
            heroVideo.muted = false;
            soundToggle.textContent = 'Desactivar Sonido';
            isMuted = false;
        } else {
            heroVideo.muted = true;
            soundToggle.textContent = 'Activar Sonido';
            isMuted = true;
        }
    });
}

// Skip video - scroll to next section
if (skipVideo) {
    skipVideo.addEventListener('click', () => {
        const conceptoSection = document.getElementById('concepto');
        if (conceptoSection) {
            const offsetTop = conceptoSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
}

// Fallback if video doesn't load
if (heroVideo) {
    heroVideo.addEventListener('error', () => {
        heroVideo.style.display = 'none';
        const hero = document.querySelector('.hero');
        if (hero) {
            hero.style.backgroundImage = 'url(assets/images/hero-fallback.jpg)';
            hero.style.backgroundSize = 'cover';
            hero.style.backgroundPosition = 'center';
        }
    });
}

// ============================================
// SCROLL ANIMATIONS
// ============================================
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, observerOptions);

// Observe all sections
document.querySelectorAll('.split-section, .arquitectura-section, .pricing-section, .gallery-section, .contact-section').forEach(section => {
    observer.observe(section);
});

// ============================================
// ARQUITECTURA INTERACTIVE SECTION
// ============================================
const houseTypeCards = document.querySelectorAll('.house-type-card');
const arquitecturaMainImage = document.getElementById('arquitectura-main-image');

// Image mapping for different house types
const houseImages = {
    standard: 'assets/images/arquitectura-standard.jpg',
    premium: 'assets/images/arquitectura-premium.jpg'
};

houseTypeCards.forEach(card => {
    card.addEventListener('click', () => {
        // Remove active class from all cards
        houseTypeCards.forEach(c => c.classList.remove('active'));
        
        // Add active class to clicked card
        card.classList.add('active');
        
        // Get house type
        const houseType = card.getAttribute('data-type');
        
        // Change main image with fade effect
        if (houseImages[houseType]) {
            arquitecturaMainImage.style.opacity = '0';
            setTimeout(() => {
                arquitecturaMainImage.src = houseImages[houseType];
                arquitecturaMainImage.alt = `Arquitectura ${houseType} Bella Vista`;
                arquitecturaMainImage.style.opacity = '1';
            }, 300);
        }
    });
});

// Set first card as active by default
if (houseTypeCards.length > 0) {
    houseTypeCards[0].classList.add('active');
}

// ============================================
// GALLERY LIGHTBOX
// ============================================
const galleryItems = document.querySelectorAll('.gallery-item');
const lightbox = document.getElementById('lightbox');
const lightboxImage = document.getElementById('lightbox-image');
const lightboxClose = document.querySelector('.lightbox-close');
const lightboxPrev = document.querySelector('.lightbox-prev');
const lightboxNext = document.querySelector('.lightbox-next');

let currentImageIndex = 0;
const galleryImages = Array.from(galleryItems).map(item => {
    const img = item.querySelector('img');
    return img ? img.src : null;
}).filter(Boolean);

// Open lightbox
galleryItems.forEach((item, index) => {
    item.addEventListener('click', () => {
        const img = item.querySelector('img');
        if (img) {
            currentImageIndex = index;
            lightboxImage.src = img.src;
            lightboxImage.alt = img.alt;
            lightbox.classList.add('active');
            document.body.style.overflow = 'hidden';
        }
    });
});

// Close lightbox
lightboxClose.addEventListener('click', () => {
    closeLightbox();
});

lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) {
        closeLightbox();
    }
});

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (lightbox.classList.contains('active')) {
        if (e.key === 'Escape') {
            closeLightbox();
        } else if (e.key === 'ArrowLeft') {
            showPreviousImage();
        } else if (e.key === 'ArrowRight') {
            showNextImage();
        }
    }
});

// Previous image
lightboxPrev.addEventListener('click', (e) => {
    e.stopPropagation();
    showPreviousImage();
});

// Next image
lightboxNext.addEventListener('click', (e) => {
    e.stopPropagation();
    showNextImage();
});

function showPreviousImage() {
    currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
    updateLightboxImage();
}

function showNextImage() {
    currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
    updateLightboxImage();
}

function updateLightboxImage() {
    lightboxImage.style.opacity = '0';
    setTimeout(() => {
        lightboxImage.src = galleryImages[currentImageIndex];
        lightboxImage.style.opacity = '1';
    }, 200);
}

function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = '';
}

// ============================================
// CONTACT FORM HANDLING
// ============================================
const contactForm = document.getElementById('contact-form');
const formMessage = document.getElementById('form-message');

contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        name: document.getElementById('name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value
    };
    
    // Show loading state
    const submitButton = contactForm.querySelector('button[type="submit"]');
    const originalButtonText = submitButton.textContent;
    submitButton.textContent = 'Enviando...';
    submitButton.disabled = true;
    
    try {
        // Backend endpoint placeholder
        const response = await fetch('/api/contact', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            showFormMessage('success', '¡Gracias! Nos pondremos en contacto contigo pronto.');
            contactForm.reset();
        } else {
            throw new Error('Error en el servidor');
        }
    } catch (error) {
        // For demo purposes, show success even if backend is not available
        console.log('Backend not available, showing success message for demo');
        showFormMessage('success', '¡Gracias! Nos pondremos en contacto contigo pronto.');
        contactForm.reset();
    } finally {
        submitButton.textContent = originalButtonText;
        submitButton.disabled = false;
    }
});

function showFormMessage(type, message) {
    formMessage.textContent = message;
    formMessage.className = `form-message ${type}`;
    
    // Scroll to message
    formMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    
    // Hide message after 5 seconds
    setTimeout(() => {
        formMessage.classList.remove('success', 'error');
        formMessage.style.display = 'none';
    }, 5000);
}

// ============================================
// BROCHURE AND PLANOS DOWNLOAD BUTTONS
// ============================================
document.querySelectorAll('.arquitectura-actions .pill-btn').forEach(button => {
    button.addEventListener('click', (e) => {
        e.preventDefault();
        const buttonText = button.textContent.trim();
        
        // Create a simple form for download
        const downloadForm = document.createElement('form');
        downloadForm.style.display = 'none';
        downloadForm.innerHTML = `
            <input type="text" name="name" placeholder="Nombre" required>
            <input type="email" name="email" placeholder="Correo" required>
            <input type="tel" name="phone" placeholder="Teléfono" required>
        `;
        
        // For demo purposes, just show an alert
        // In production, this would open a modal with the form
        alert(`Para descargar ${buttonText.toLowerCase()}, por favor completa el formulario de contacto o llámanos directamente.`);
        
        // Scroll to contact form
        const contactoSection = document.getElementById('contacto');
        if (contactoSection) {
            const offsetTop = contactoSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// ============================================
// PRICING CARD BUTTONS
// ============================================
document.querySelectorAll('.pricing-card .pill-btn').forEach(button => {
    button.addEventListener('click', () => {
        // Scroll to contact form
        const contactoSection = document.getElementById('contacto');
        if (contactoSection) {
            const offsetTop = contactoSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
            
            // Focus on name input after scroll
            setTimeout(() => {
                document.getElementById('name').focus();
            }, 1000);
        }
    });
});

// ============================================
// FLOATING CTA BUTTON
// ============================================
const floatingCTA = document.querySelector('.floating-cta');
if (floatingCTA) {
    floatingCTA.addEventListener('click', (e) => {
        e.preventDefault();
        const contactoSection = document.getElementById('contacto');
        if (contactoSection) {
            const offsetTop = contactoSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
}

// ============================================
// SMOOTH SCROLL POLYFILL FOR OLDER BROWSERS
// ============================================
if (!('scrollBehavior' in document.documentElement.style)) {
    const script = document.createElement('script');
    script.src = 'https://cdn.jsdelivr.net/gh/cferdinandi/smooth-scroll@15/dist/smooth-scroll.polyfills.min.js';
    document.head.appendChild(script);
}

// ============================================
// PERFORMANCE OPTIMIZATION
// ============================================
// Lazy load images
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                if (img.dataset.src) {
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                    observer.unobserve(img);
                }
            }
        });
    });
    
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ============================================
// INITIALIZE ON DOM LOAD
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    // Add visible class to hero section immediately
    const hero = document.querySelector('.hero');
    if (hero) {
        hero.style.opacity = '1';
    }
    
    // Initialize scroll position
    window.scrollTo(0, 0);
});
