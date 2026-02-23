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

// ============================================
// SMOOTH SCROLL FOR NAVIGATION LINKS
// ============================================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        
        if (targetId === '#') return;
        
        const targetElement = document.querySelector(targetId);
        if (targetElement) {
            const offsetTop = targetElement.offsetTop - 80;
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
let isSoundOn = false;

soundToggle.addEventListener('click', () => {
    if (isSoundOn) {
        heroVideo.muted = true;
        soundToggle.textContent = 'Activate Sound';
        isSoundOn = false;
    } else {
        heroVideo.muted = false;
        soundToggle.textContent = 'Mute Sound';
        isSoundOn = true;
    }
});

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

// Observe all elements that need animation
document.addEventListener('DOMContentLoaded', () => {
    // Section titles
    document.querySelectorAll('.section-title').forEach(el => {
        observer.observe(el);
    });
    
    // Section texts
    document.querySelectorAll('.section-text').forEach(el => {
        observer.observe(el);
    });
    
    // House type cards
    document.querySelectorAll('.house-type-card').forEach(el => {
        observer.observe(el);
    });
    
    // Amenidad items
    document.querySelectorAll('.amenidad-item').forEach(el => {
        observer.observe(el);
    });
    
    // Precio cards
    document.querySelectorAll('.precio-card').forEach(el => {
        observer.observe(el);
    });
    
    // Galeria items
    document.querySelectorAll('.galeria-item').forEach(el => {
        observer.observe(el);
    });
});

// ============================================
// ARQUITECTURA INTERACTIVE SECTION
// ============================================
const houseTypeCards = document.querySelectorAll('.house-type-card');
const arquitecturaMainImage = document.getElementById('arquitectura-main-image');

// Image mapping for different house types
const houseImages = {
    standard: 'assets/images/arquitectura-main.jpg',
    premium: 'assets/images/arquitectura-premium.jpg',
    luxury: 'assets/images/arquitectura-luxury.jpg'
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
        if (arquitecturaMainImage && houseImages[houseType]) {
            arquitecturaMainImage.style.opacity = '0';
            setTimeout(() => {
                arquitecturaMainImage.src = houseImages[houseType];
                arquitecturaMainImage.alt = `Arquitectura ${houseType} - Bella Vista`;
                arquitecturaMainImage.style.opacity = '1';
            }, 300);
        }
    });
});

// ============================================
// GALLERY LIGHTBOX
// ============================================
const lightbox = document.getElementById('lightbox');
const lightboxImage = document.getElementById('lightbox-image');
const lightboxClose = document.querySelector('.lightbox-close');
const lightboxPrev = document.querySelector('.lightbox-prev');
const lightboxNext = document.querySelector('.lightbox-next');
const galeriaItems = document.querySelectorAll('.galeria-item');

let currentImageIndex = 0;
const galleryImages = Array.from(galeriaItems).map(item => 
    item.getAttribute('data-image')
);

galeriaItems.forEach((item, index) => {
    item.addEventListener('click', () => {
        currentImageIndex = index;
        openLightbox(galleryImages[index]);
    });
});

function openLightbox(imageSrc) {
    lightboxImage.src = imageSrc;
    lightbox.classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = '';
}

function showNextImage() {
    currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex];
}

function showPrevImage() {
    currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex];
}

lightboxClose.addEventListener('click', closeLightbox);
lightboxNext.addEventListener('click', showNextImage);
lightboxPrev.addEventListener('click', showPrevImage);

// Close lightbox on background click
lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) {
        closeLightbox();
    }
});

// Keyboard navigation for lightbox
document.addEventListener('keydown', (e) => {
    if (lightbox.classList.contains('active')) {
        if (e.key === 'Escape') {
            closeLightbox();
        } else if (e.key === 'ArrowRight') {
            showNextImage();
        } else if (e.key === 'ArrowLeft') {
            showPrevImage();
        }
    }
});

// ============================================
// CONTACT FORM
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
    const submitButton = contactForm.querySelector('.form-submit');
    const originalText = submitButton.textContent;
    submitButton.textContent = 'Enviando...';
    submitButton.disabled = true;
    
    try {
        // Backend-ready structure - replace with actual endpoint
        const response = await fetch('/api/contact', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        // For now, simulate success (remove this when backend is ready)
        // In production, use: if (response.ok) { ... }
        setTimeout(() => {
            showFormMessage('success', '¡Gracias por contactarnos! Nos pondremos en contacto contigo pronto.');
            contactForm.reset();
            submitButton.textContent = originalText;
            submitButton.disabled = false;
        }, 1000);
        
    } catch (error) {
        showFormMessage('error', 'Hubo un error al enviar el formulario. Por favor, intenta nuevamente.');
        submitButton.textContent = originalText;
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
// MOBILE MENU TOGGLE (if needed)
// ============================================
const navbarMenu = document.querySelector('.navbar-menu');
const navLinks = document.querySelectorAll('.nav-link');

navLinks.forEach(link => {
    link.addEventListener('click', () => {
        if (window.innerWidth <= 768) {
            navbarMenu.classList.remove('active');
        }
    });
});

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
                    imageObserver.unobserve(img);
                }
            }
        });
    });
    
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ============================================
// PARALLAX EFFECT (Optional enhancement)
// ============================================
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero');
    
    if (hero) {
        const heroVideo = hero.querySelector('.hero-video');
        if (heroVideo && scrolled < window.innerHeight) {
            heroVideo.style.transform = `translate(-50%, ${-50 + scrolled * 0.3}%)`;
        }
    }
});

// ============================================
// PREVENT FLASH OF UNSTYLED CONTENT
// ============================================
document.documentElement.style.visibility = 'hidden';
window.addEventListener('load', () => {
    document.documentElement.style.visibility = 'visible';
});
