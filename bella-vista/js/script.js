/**
 * BELLA VISTA - Premium Real Estate Website
 * Cinematic Interactions & Smooth Animations
 */

// ===============================================
// INITIALIZATION & DOM ELEMENTS
// ===============================================
document.addEventListener('DOMContentLoaded', function() {
    initLoader();
    initNavbar();
    initHero();
    initArquitectura();
    initGallery();
    initContactForm();
    initScrollReveal();
    initSmoothScroll();
});

// ===============================================
// LOADER FUNCTIONALITY
// ===============================================
function initLoader() {
    const loader = document.getElementById('loader');
    
    // Hide loader after 2.5 seconds with smooth transition
    setTimeout(() => {
        loader.classList.add('hidden');
        
        // Remove from DOM after transition
        setTimeout(() => {
            loader.style.display = 'none';
        }, 1000);
    }, 2500);
}

// ===============================================
// NAVBAR FUNCTIONALITY
// ===============================================
function initNavbar() {
    const navbar = document.getElementById('navbar');
    const mobileToggle = document.querySelector('.mobile-menu-toggle');
    const navMenu = document.querySelector('.navbar-menu');
    const navLinks = document.querySelectorAll('.navbar-menu a');
    
    // Navbar scroll effect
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
    
    // Mobile menu toggle
    if (mobileToggle) {
        mobileToggle.addEventListener('click', () => {
            navMenu.classList.toggle('active');
            
            // Animate burger icon
            const spans = mobileToggle.querySelectorAll('span');
            spans[0].style.transform = navMenu.classList.contains('active') 
                ? 'rotate(45deg) translateY(8px)' 
                : 'none';
            spans[1].style.opacity = navMenu.classList.contains('active') ? '0' : '1';
            spans[2].style.transform = navMenu.classList.contains('active') 
                ? 'rotate(-45deg) translateY(-8px)' 
                : 'none';
        });
    }
    
    // Close mobile menu on link click
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
                const spans = mobileToggle.querySelectorAll('span');
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    });
}

// ===============================================
// HERO SECTION FUNCTIONALITY
// ===============================================
function initHero() {
    const heroVideo = document.getElementById('hero-video');
    const soundToggle = document.getElementById('sound-toggle');
    const skipVideo = document.getElementById('skip-video');
    const visitBtn = document.getElementById('visit-btn');
    
    let isMuted = true;
    
    // Sound toggle functionality
    if (soundToggle && heroVideo) {
        soundToggle.addEventListener('click', () => {
            isMuted = !isMuted;
            heroVideo.muted = isMuted;
            soundToggle.textContent = isMuted ? 'Activar Sonido' : 'Desactivar Sonido';
        });
    }
    
    // Skip video - scroll to next section
    if (skipVideo) {
        skipVideo.addEventListener('click', () => {
            const concepto = document.getElementById('concepto');
            if (concepto) {
                concepto.scrollIntoView({ behavior: 'smooth' });
            }
        });
    }
    
    // Visit button - scroll to contact
    if (visitBtn) {
        visitBtn.addEventListener('click', () => {
            const contacto = document.getElementById('contacto');
            if (contacto) {
                contacto.scrollIntoView({ behavior: 'smooth' });
            }
        });
    }
}

// ===============================================
// ARQUITECTURA SECTION - INTERACTIVE CARDS
// ===============================================
function initArquitectura() {
    const arqCards = document.querySelectorAll('.arq-card');
    const mainImage = document.getElementById('arq-main-image');
    
    arqCards.forEach(card => {
        card.addEventListener('click', () => {
            // Remove active class from all cards
            arqCards.forEach(c => c.classList.remove('active'));
            
            // Add active class to clicked card
            card.classList.add('active');
            
            // Change main image with fade effect
            const newImage = card.getAttribute('data-image');
            if (mainImage && newImage) {
                mainImage.style.opacity = '0';
                
                setTimeout(() => {
                    mainImage.src = newImage;
                    mainImage.style.opacity = '1';
                }, 300);
            }
        });
    });
}

// ===============================================
// GALLERY & LIGHTBOX FUNCTIONALITY
// ===============================================
function initGallery() {
    const galleryItems = document.querySelectorAll('.galeria-item');
    const lightbox = document.getElementById('lightbox');
    const lightboxImage = document.getElementById('lightbox-image');
    const lightboxClose = document.querySelector('.lightbox-close');
    const lightboxPrev = document.querySelector('.lightbox-prev');
    const lightboxNext = document.querySelector('.lightbox-next');
    
    let currentImageIndex = 0;
    const images = Array.from(galleryItems).map(item => item.querySelector('img').src);
    
    // Open lightbox
    galleryItems.forEach((item, index) => {
        item.addEventListener('click', () => {
            currentImageIndex = index;
            openLightbox(images[currentImageIndex]);
        });
    });
    
    // Close lightbox
    if (lightboxClose) {
        lightboxClose.addEventListener('click', closeLightbox);
    }
    
    // Close on background click
    if (lightbox) {
        lightbox.addEventListener('click', (e) => {
            if (e.target === lightbox) {
                closeLightbox();
            }
        });
    }
    
    // Previous image
    if (lightboxPrev) {
        lightboxPrev.addEventListener('click', () => {
            currentImageIndex = (currentImageIndex - 1 + images.length) % images.length;
            lightboxImage.src = images[currentImageIndex];
        });
    }
    
    // Next image
    if (lightboxNext) {
        lightboxNext.addEventListener('click', () => {
            currentImageIndex = (currentImageIndex + 1) % images.length;
            lightboxImage.src = images[currentImageIndex];
        });
    }
    
    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (!lightbox.classList.contains('active')) return;
        
        if (e.key === 'Escape') {
            closeLightbox();
        } else if (e.key === 'ArrowLeft') {
            currentImageIndex = (currentImageIndex - 1 + images.length) % images.length;
            lightboxImage.src = images[currentImageIndex];
        } else if (e.key === 'ArrowRight') {
            currentImageIndex = (currentImageIndex + 1) % images.length;
            lightboxImage.src = images[currentImageIndex];
        }
    });
    
    function openLightbox(imageSrc) {
        lightboxImage.src = imageSrc;
        lightbox.classList.add('active');
        document.body.style.overflow = 'hidden';
    }
    
    function closeLightbox() {
        lightbox.classList.remove('active');
        document.body.style.overflow = 'auto';
    }
}

// ===============================================
// CONTACT FORM FUNCTIONALITY
// ===============================================
function initContactForm() {
    const contactForm = document.getElementById('contact-form');
    const formSuccess = document.getElementById('form-success');
    
    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            // Get form data
            const formData = {
                name: document.getElementById('name').value,
                email: document.getElementById('email').value,
                phone: document.getElementById('phone').value,
                message: document.getElementById('message').value || ''
            };
            
            // Simulate API call (replace with actual endpoint)
            try {
                // Uncomment and modify when backend is ready
                // const response = await fetch('/api/contact', {
                //     method: 'POST',
                //     headers: {
                //         'Content-Type': 'application/json',
                //     },
                //     body: JSON.stringify(formData)
                // });
                
                // if (!response.ok) throw new Error('Error al enviar');
                
                // Simulate success
                setTimeout(() => {
                    contactForm.style.display = 'none';
                    formSuccess.classList.add('active');
                    
                    // Reset form after 5 seconds
                    setTimeout(() => {
                        contactForm.reset();
                        contactForm.style.display = 'flex';
                        formSuccess.classList.remove('active');
                    }, 5000);
                }, 500);
                
                // Log for development
                console.log('Form submitted:', formData);
                
            } catch (error) {
                console.error('Error:', error);
                alert('Hubo un error al enviar el formulario. Por favor, intenta nuevamente.');
            }
        });
    }
    
    // Add precio card button functionality
    const precioBtns = document.querySelectorAll('.btn-precio');
    precioBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const contacto = document.getElementById('contacto');
            if (contacto) {
                contacto.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

// ===============================================
// SCROLL REVEAL ANIMATIONS
// ===============================================
function initScrollReveal() {
    const revealElements = document.querySelectorAll('.split-section, .precio-card, .amenidad-item, .galeria-item');
    
    const observerOptions = {
        threshold: 0.15,
        rootMargin: '0px 0px -100px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('reveal', 'active');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    revealElements.forEach(element => {
        element.classList.add('reveal');
        observer.observe(element);
    });
}

// ===============================================
// SMOOTH SCROLL FOR NAVIGATION LINKS
// ===============================================
function initSmoothScroll() {
    const navLinks = document.querySelectorAll('.navbar-menu a[href^="#"]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            
            const targetId = link.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                const navbarHeight = document.getElementById('navbar').offsetHeight;
                const targetPosition = targetSection.offsetTop - navbarHeight;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// ===============================================
// PARALLAX EFFECT FOR HERO VIDEO
// ===============================================
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.getElementById('hero');
    const heroVideo = document.getElementById('hero-video');
    
    if (hero && heroVideo && scrolled < window.innerHeight) {
        heroVideo.style.transform = `translate(-50%, -${50 + scrolled * 0.05}%)`;
    }
});

// ===============================================
// PERFORMANCE OPTIMIZATIONS
// ===============================================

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
    
    const lazyImages = document.querySelectorAll('img[data-src]');
    lazyImages.forEach(img => imageObserver.observe(img));
}

// Debounce function for performance
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Optimized scroll handler
const optimizedScroll = debounce(() => {
    // Additional scroll-based animations can be added here
}, 10);

window.addEventListener('scroll', optimizedScroll);

// ===============================================
// UTILITY FUNCTIONS
// ===============================================

// Check if element is in viewport
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Smooth animation helper
function animateValue(obj, start, end, duration, callback) {
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        const value = Math.floor(progress * (end - start) + start);
        callback(value);
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

// Console welcome message
console.log('%cBella Vista', 'font-size: 24px; font-weight: bold; color: #c9a866;');
console.log('%cVive la comodidad que mereces', 'font-size: 14px; color: #0a2e2e;');
console.log('%c© 2026 Bella Vista - Premium Real Estate', 'font-size: 12px; color: #8b949e;');
