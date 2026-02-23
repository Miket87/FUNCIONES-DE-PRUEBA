// ========================================
// INITIALIZATION
// ========================================
document.addEventListener('DOMContentLoaded', () => {
    initLoader();
    initNavbar();
    initHero();
    initArquitectura();
    initGallery();
    initContactForm();
    initSmoothScroll();
    initScrollAnimations();
    initMobileMenu();
});

// ========================================
// LOADER
// ========================================
function initLoader() {
    const loader = document.getElementById('loader');
    
    // Hide loader after 3 seconds with fade transition
    setTimeout(() => {
        loader.classList.add('hidden');
        
        // Remove from DOM after transition
        setTimeout(() => {
            loader.style.display = 'none';
        }, 1000);
    }, 3000);
}

// ========================================
// NAVBAR
// ========================================
function initNavbar() {
    const navbar = document.getElementById('navbar');
    let lastScroll = 0;
    
    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;
        
        // Add scrolled class for blur effect
        if (currentScroll > 100) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
        
        lastScroll = currentScroll;
    });
}

// ========================================
// HERO VIDEO & CONTROLS
// ========================================
function initHero() {
    const video = document.getElementById('hero-video');
    const soundBtn = document.getElementById('sound-btn');
    const skipBtn = document.getElementById('skip-btn');
    const soundIcon = document.getElementById('sound-icon');
    let isMuted = true;
    
    // Sound toggle
    soundBtn.addEventListener('click', () => {
        isMuted = !isMuted;
        video.muted = isMuted;
        
        soundIcon.textContent = isMuted ? '🔇' : '🔊';
        soundBtn.innerHTML = isMuted 
            ? '<span id="sound-icon">🔇</span> Activar Sonido' 
            : '<span id="sound-icon">🔊</span> Desactivar Sonido';
    });
    
    // Skip video - smooth scroll to next section
    skipBtn.addEventListener('click', () => {
        const nextSection = document.getElementById('concepto');
        nextSection.scrollIntoView({ behavior: 'smooth' });
    });
    
    // Ensure video autoplays
    video.play().catch(error => {
        console.log('Autoplay prevented:', error);
    });
}

// ========================================
// ARQUITECTURA INTERACTIVE CARDS
// ========================================
function initArquitectura() {
    const cards = document.querySelectorAll('.arq-card');
    const mainImage = document.getElementById('arq-image');
    
    // Image sources for each type
    const images = {
        residencia: 'assets/images/arquitectura-main.jpg',
        espacios: 'assets/images/arquitectura-espacios.jpg',
        acabados: 'assets/images/arquitectura-acabados.jpg'
    };
    
    cards.forEach(card => {
        card.addEventListener('click', () => {
            // Remove active class from all cards
            cards.forEach(c => c.classList.remove('active'));
            
            // Add active class to clicked card
            card.classList.add('active');
            
            // Change image with fade effect
            const type = card.dataset.type;
            if (images[type]) {
                mainImage.style.opacity = '0';
                
                setTimeout(() => {
                    mainImage.src = images[type];
                    mainImage.style.opacity = '1';
                }, 300);
            }
        });
    });
}

// ========================================
// GALLERY & LIGHTBOX
// ========================================
function initGallery() {
    const galleryItems = document.querySelectorAll('.gallery-item');
    const lightbox = document.getElementById('lightbox');
    const lightboxImage = document.getElementById('lightbox-image');
    const closeBtn = document.querySelector('.lightbox-close');
    const prevBtn = document.querySelector('.lightbox-prev');
    const nextBtn = document.querySelector('.lightbox-next');
    
    let currentIndex = 0;
    const images = Array.from(galleryItems).map(item => item.querySelector('img').src);
    
    // Open lightbox
    galleryItems.forEach((item, index) => {
        item.addEventListener('click', () => {
            currentIndex = index;
            openLightbox();
        });
    });
    
    // Close lightbox
    closeBtn.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', (e) => {
        if (e.target === lightbox) {
            closeLightbox();
        }
    });
    
    // Navigation
    prevBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        currentIndex = (currentIndex - 1 + images.length) % images.length;
        updateLightboxImage();
    });
    
    nextBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        currentIndex = (currentIndex + 1) % images.length;
        updateLightboxImage();
    });
    
    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (!lightbox.classList.contains('active')) return;
        
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowLeft') prevBtn.click();
        if (e.key === 'ArrowRight') nextBtn.click();
    });
    
    function openLightbox() {
        lightbox.classList.add('active');
        updateLightboxImage();
        document.body.style.overflow = 'hidden';
    }
    
    function closeLightbox() {
        lightbox.classList.remove('active');
        document.body.style.overflow = '';
    }
    
    function updateLightboxImage() {
        lightboxImage.src = images[currentIndex];
    }
}

// ========================================
// CONTACT FORM
// ========================================
function initContactForm() {
    const form = document.getElementById('contact-form');
    const successMessage = document.getElementById('form-success');
    
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Get form data
        const formData = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            message: document.getElementById('message').value || ''
        };
        
        // Validate
        if (!formData.name || !formData.email || !formData.phone) {
            alert('Por favor completa todos los campos requeridos.');
            return;
        }
        
        // Email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(formData.email)) {
            alert('Por favor ingresa un correo electrónico válido.');
            return;
        }
        
        try {
            // Backend-ready structure - replace with your actual endpoint
            /*
            const response = await fetch('/api/contact', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            if (!response.ok) {
                throw new Error('Error al enviar el formulario');
            }
            */
            
            // Simulate successful submission
            setTimeout(() => {
                // Hide form
                form.style.display = 'none';
                
                // Show success message
                successMessage.classList.add('active');
                
                // Reset form
                form.reset();
                
                // Reset after 5 seconds
                setTimeout(() => {
                    successMessage.classList.remove('active');
                    form.style.display = 'grid';
                }, 5000);
            }, 500);
            
        } catch (error) {
            console.error('Error:', error);
            alert('Hubo un error al enviar el mensaje. Por favor intenta nuevamente.');
        }
    });
}

// ========================================
// SMOOTH SCROLL FOR NAV LINKS
// ========================================
function initSmoothScroll() {
    const navLinks = document.querySelectorAll('.nav-link');
    const floatingBtn = document.querySelector('.floating-btn');
    
    // Nav links
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                // Close mobile menu if open
                const menu = document.querySelector('.navbar-menu');
                menu.classList.remove('active');
                
                // Smooth scroll
                const offsetTop = targetSection.offsetTop - 80;
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Floating button
    if (floatingBtn) {
        floatingBtn.addEventListener('click', (e) => {
            e.preventDefault();
            const contactSection = document.getElementById('contacto');
            if (contactSection) {
                contactSection.scrollIntoView({ behavior: 'smooth' });
            }
        });
    }
}

// ========================================
// SCROLL ANIMATIONS (AOS-like)
// ========================================
function initScrollAnimations() {
    const animatedElements = document.querySelectorAll('[data-aos]');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('aos-animate');
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    });
    
    animatedElements.forEach(element => {
        observer.observe(element);
    });
}

// ========================================
// MOBILE MENU TOGGLE
// ========================================
function initMobileMenu() {
    const toggle = document.querySelector('.navbar-toggle');
    const menu = document.querySelector('.navbar-menu');
    
    if (toggle) {
        toggle.addEventListener('click', () => {
            menu.classList.toggle('active');
            toggle.classList.toggle('active');
        });
        
        // Close menu when clicking outside
        document.addEventListener('click', (e) => {
            if (!toggle.contains(e.target) && !menu.contains(e.target)) {
                menu.classList.remove('active');
                toggle.classList.remove('active');
            }
        });
    }
}

// ========================================
// UTILITY FUNCTIONS
// ========================================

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

// Throttle function for scroll events
function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// ========================================
// PERFORMANCE OPTIMIZATIONS
// ========================================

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
    
    // Observe all images with data-src attribute
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ========================================
// ADDITIONAL FEATURES
// ========================================

// Add scroll progress indicator (optional)
function addScrollProgress() {
    const progressBar = document.createElement('div');
    progressBar.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 0;
        height: 3px;
        background: linear-gradient(to right, var(--accent-gold), var(--accent-sand));
        z-index: 10001;
        transition: width 0.1s ease;
    `;
    document.body.appendChild(progressBar);
    
    window.addEventListener('scroll', throttle(() => {
        const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (window.pageYOffset / windowHeight) * 100;
        progressBar.style.width = scrolled + '%';
    }, 100));
}

// Uncomment to enable scroll progress bar
// addScrollProgress();

// ========================================
// SMOOTH PAGE TRANSITIONS
// ========================================
window.addEventListener('beforeunload', () => {
    window.scrollTo(0, 0);
});

// ========================================
// PRICING BUTTON HANDLERS
// ========================================
document.querySelectorAll('.pricing-card .pill-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const contactSection = document.getElementById('contacto');
        if (contactSection) {
            contactSection.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// ========================================
// CONSOLE MESSAGE
// ========================================
console.log('%c Bella Vista - Premium Real Estate Website', 'color: #c9a871; font-size: 20px; font-weight: bold;');
console.log('%c Diseñado con atención al detalle', 'color: #888; font-size: 12px;');
