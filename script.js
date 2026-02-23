// ========================================
// LOADER
// ========================================

window.addEventListener('load', () => {
    const loader = document.getElementById('loader');
    setTimeout(() => {
        loader.classList.add('hidden');
    }, 2500);
});

// ========================================
// NAVBAR SCROLL EFFECT
// ========================================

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

// ========================================
// SMOOTH SCROLL NAVIGATION
// ========================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        
        if (target) {
            const offsetTop = target.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
            
            // Close mobile menu if open
            const navMenu = document.querySelector('.navbar-menu');
            if (navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
            }
        }
    });
});

// ========================================
// MOBILE MENU TOGGLE
// ========================================

const navbarToggle = document.querySelector('.navbar-toggle');
const navbarMenu = document.querySelector('.navbar-menu');

if (navbarToggle) {
    navbarToggle.addEventListener('click', () => {
        navbarMenu.classList.toggle('active');
        navbarToggle.classList.toggle('active');
    });
}

// ========================================
// HERO VIDEO CONTROLS
// ========================================

const heroVideo = document.getElementById('heroVideo');
const toggleSoundBtn = document.getElementById('toggleSound');
const skipVideoBtn = document.getElementById('skipVideo');

let isMuted = true;

if (toggleSoundBtn && heroVideo) {
    toggleSoundBtn.addEventListener('click', () => {
        isMuted = !isMuted;
        heroVideo.muted = isMuted;
        toggleSoundBtn.textContent = isMuted ? 'Activar Sonido' : 'Desactivar Sonido';
    });
}

if (skipVideoBtn) {
    skipVideoBtn.addEventListener('click', () => {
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

// ========================================
// FLOATING CTA
// ========================================

const floatingCta = document.querySelector('.floating-cta');

if (floatingCta) {
    floatingCta.addEventListener('click', (e) => {
        e.preventDefault();
        const contactSection = document.getElementById('contacto');
        if (contactSection) {
            const offsetTop = contactSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
}

// ========================================
// ARQUITECTURA INTERACTIVE CARDS
// ========================================

const archCards = document.querySelectorAll('.arch-card');
const arquitecturaImage = document.getElementById('arquitecturaImage');

archCards.forEach(card => {
    card.addEventListener('click', () => {
        // Remove active class from all cards
        archCards.forEach(c => c.classList.remove('active'));
        
        // Add active class to clicked card
        card.classList.add('active');
        
        // Change image
        const newImageSrc = card.getAttribute('data-image');
        if (arquitecturaImage && newImageSrc) {
            arquitecturaImage.style.opacity = '0';
            
            setTimeout(() => {
                arquitecturaImage.src = newImageSrc;
                arquitecturaImage.style.transition = 'opacity 0.6s ease';
                arquitecturaImage.style.opacity = '1';
            }, 300);
        }
    });
});

// Set first card as active by default
if (archCards.length > 0) {
    archCards[0].classList.add('active');
}

// ========================================
// GALLERY LIGHTBOX
// ========================================

const galleryItems = document.querySelectorAll('.gallery-item');
const lightbox = document.getElementById('lightbox');
const lightboxImage = document.getElementById('lightboxImage');
const lightboxClose = document.querySelector('.lightbox-close');
const lightboxPrev = document.querySelector('.lightbox-prev');
const lightboxNext = document.querySelector('.lightbox-next');

let currentImageIndex = 0;
const galleryImages = [];

// Collect all gallery images
galleryItems.forEach((item, index) => {
    const img = item.querySelector('img');
    if (img) {
        galleryImages.push({
            src: img.src,
            alt: img.alt
        });
        
        item.addEventListener('click', () => {
            openLightbox(index);
        });
    }
});

function openLightbox(index) {
    currentImageIndex = index;
    lightboxImage.src = galleryImages[index].src;
    lightboxImage.alt = galleryImages[index].alt;
    lightbox.classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = '';
}

function showPrevImage() {
    currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex].src;
    lightboxImage.alt = galleryImages[currentImageIndex].alt;
}

function showNextImage() {
    currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex].src;
    lightboxImage.alt = galleryImages[currentImageIndex].alt;
}

if (lightboxClose) {
    lightboxClose.addEventListener('click', closeLightbox);
}

if (lightboxPrev) {
    lightboxPrev.addEventListener('click', showPrevImage);
}

if (lightboxNext) {
    lightboxNext.addEventListener('click', showNextImage);
}

// Close lightbox on background click
if (lightbox) {
    lightbox.addEventListener('click', (e) => {
        if (e.target === lightbox) {
            closeLightbox();
        }
    });
}

// Keyboard navigation for lightbox
document.addEventListener('keydown', (e) => {
    if (lightbox.classList.contains('active')) {
        if (e.key === 'Escape') {
            closeLightbox();
        } else if (e.key === 'ArrowLeft') {
            showPrevImage();
        } else if (e.key === 'ArrowRight') {
            showNextImage();
        }
    }
});

// ========================================
// PRICING BUTTONS
// ========================================

const pricingButtons = document.querySelectorAll('.btn-pricing');

pricingButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const contactSection = document.getElementById('contacto');
        if (contactSection) {
            const offsetTop = contactSection.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// ========================================
// CONTACT FORM
// ========================================

const contactForm = document.getElementById('contactForm');
const formMessage = document.getElementById('formMessage');

if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            message: document.getElementById('message').value || ''
        };
        
        // Basic validation
        if (!formData.name || !formData.email || !formData.phone) {
            showFormMessage('Por favor completa todos los campos requeridos.', 'error');
            return;
        }
        
        // Email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(formData.email)) {
            showFormMessage('Por favor ingresa un correo electrónico válido.', 'error');
            return;
        }
        
        try {
            // Simulate form submission
            // In production, replace with actual fetch to your backend
            await simulateFormSubmission(formData);
            
            showFormMessage('¡Gracias por tu mensaje! Nos pondremos en contacto contigo pronto.', 'success');
            contactForm.reset();
            
        } catch (error) {
            showFormMessage('Hubo un error al enviar el formulario. Por favor intenta nuevamente.', 'error');
        }
    });
}

function showFormMessage(message, type) {
    formMessage.textContent = message;
    formMessage.className = `form-message ${type}`;
    
    setTimeout(() => {
        formMessage.className = 'form-message';
    }, 5000);
}

function simulateFormSubmission(data) {
    return new Promise((resolve) => {
        setTimeout(() => {
            console.log('Form submitted:', data);
            resolve();
        }, 1000);
    });
    
    // For production, use actual fetch:
    /*
    return fetch('/api/contact', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });
    */
}

// ========================================
// SCROLL ANIMATIONS
// ========================================

const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('fade-in');
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

// Observe sections for scroll animations
const sections = document.querySelectorAll('.split-section, .pricing-section, .gallery-section, .contact-section');
sections.forEach(section => {
    observer.observe(section);
});

// ========================================
// PERFORMANCE OPTIMIZATIONS
// ========================================

// Lazy load images
if ('loading' in HTMLImageElement.prototype) {
    const images = document.querySelectorAll('img[loading="lazy"]');
    images.forEach(img => {
        img.src = img.dataset.src;
    });
} else {
    // Fallback for browsers that don't support lazy loading
    const script = document.createElement('script');
    script.src = 'https://cdnjs.cloudflare.com/ajax/libs/lazysizes/5.3.2/lazysizes.min.js';
    document.body.appendChild(script);
}

// Debounce scroll events for better performance
function debounce(func, wait = 10, immediate = true) {
    let timeout;
    return function() {
        const context = this;
        const args = arguments;
        const later = function() {
            timeout = null;
            if (!immediate) func.apply(context, args);
        };
        const callNow = immediate && !timeout;
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
        if (callNow) func.apply(context, args);
    };
}

// Apply debounce to scroll handler
const debouncedScroll = debounce(() => {
    const currentScroll = window.pageYOffset;
    
    if (currentScroll > 100) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

window.addEventListener('scroll', debouncedScroll);

// ========================================
// PRELOAD CRITICAL RESOURCES
// ========================================

window.addEventListener('DOMContentLoaded', () => {
    // Preload hero video
    if (heroVideo) {
        heroVideo.load();
    }
    
    // Add smooth scroll behavior to html
    document.documentElement.style.scrollBehavior = 'smooth';
});

// ========================================
// ACCESSIBILITY ENHANCEMENTS
// ========================================

// Focus trap for mobile menu
const focusableElements = 'a[href], button:not([disabled]), textarea, input, select';

document.addEventListener('keydown', (e) => {
    if (navbarMenu && navbarMenu.classList.contains('active')) {
        const focusables = navbarMenu.querySelectorAll(focusableElements);
        const firstFocusable = focusables[0];
        const lastFocusable = focusables[focusables.length - 1];
        
        if (e.key === 'Tab') {
            if (e.shiftKey) {
                if (document.activeElement === firstFocusable) {
                    e.preventDefault();
                    lastFocusable.focus();
                }
            } else {
                if (document.activeElement === lastFocusable) {
                    e.preventDefault();
                    firstFocusable.focus();
                }
            }
        }
        
        if (e.key === 'Escape') {
            navbarMenu.classList.remove('active');
            navbarToggle.focus();
        }
    }
});

// ========================================
// CONSOLE GREETING
// ========================================

console.log('%c🏠 Bella Vista', 'font-size: 24px; font-weight: bold; color: #c9a961;');
console.log('%cVive la comodidad que mereces', 'font-size: 14px; color: #666;');
console.log('%cWebsite by Premium Real Estate Development', 'font-size: 12px; color: #999; font-style: italic;');
