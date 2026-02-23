// ===================================
// LOADER ANIMATION
// ===================================
window.addEventListener('load', () => {
    const loader = document.getElementById('loader');
    
    setTimeout(() => {
        loader.classList.add('hidden');
    }, 2500);
});

// ===================================
// NAVBAR SCROLL EFFECT
// ===================================
const navbar = document.getElementById('navbar');

window.addEventListener('scroll', () => {
    if (window.scrollY > 100) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// ===================================
// SMOOTH SCROLL FOR NAVIGATION
// ===================================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        
        if (target) {
            const offsetTop = target.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// ===================================
// HERO VIDEO CONTROLS
// ===================================
const heroVideo = document.getElementById('hero-video');
const soundBtn = document.getElementById('sound-btn');
const skipBtn = document.getElementById('skip-btn');

// Toggle sound
soundBtn.addEventListener('click', () => {
    if (heroVideo.muted) {
        heroVideo.muted = false;
        soundBtn.textContent = 'Desactivar Sonido';
    } else {
        heroVideo.muted = true;
        soundBtn.textContent = 'Activar Sonido';
    }
});

// Skip video - scroll to next section
skipBtn.addEventListener('click', () => {
    const conceptoSection = document.getElementById('concepto');
    const offsetTop = conceptoSection.offsetTop - 80;
    window.scrollTo({
        top: offsetTop,
        behavior: 'smooth'
    });
});

// ===================================
// ARQUITECTURA INTERACTIVE CARDS
// ===================================
const arqCards = document.querySelectorAll('.arq-card');
const arqImage = document.getElementById('arq-image');

arqCards.forEach(card => {
    card.addEventListener('click', () => {
        // Remove active class from all cards
        arqCards.forEach(c => c.classList.remove('active'));
        
        // Add active class to clicked card
        card.classList.add('active');
        
        // Change image with fade effect
        const newImage = card.getAttribute('data-image');
        
        arqImage.style.opacity = '0';
        
        setTimeout(() => {
            arqImage.src = newImage;
            arqImage.style.opacity = '1';
        }, 300);
    });
});

// ===================================
// GALLERY LIGHTBOX
// ===================================
const galleryItems = document.querySelectorAll('.gallery-item');
const lightbox = document.getElementById('lightbox');
const lightboxImage = document.getElementById('lightbox-image');
const lightboxClose = document.querySelector('.lightbox-close');
const lightboxPrev = document.querySelector('.lightbox-prev');
const lightboxNext = document.querySelector('.lightbox-next');

let currentImageIndex = 0;
const galleryImages = Array.from(galleryItems).map(item => {
    return item.querySelector('img').src;
});

// Open lightbox
galleryItems.forEach((item, index) => {
    item.addEventListener('click', () => {
        currentImageIndex = index;
        openLightbox(galleryImages[currentImageIndex]);
    });
});

function openLightbox(imageSrc) {
    lightbox.classList.add('active');
    lightboxImage.src = imageSrc;
    document.body.style.overflow = 'hidden';
}

function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = 'auto';
}

// Close lightbox
lightboxClose.addEventListener('click', closeLightbox);

lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) {
        closeLightbox();
    }
});

// Previous image
lightboxPrev.addEventListener('click', () => {
    currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex];
});

// Next image
lightboxNext.addEventListener('click', () => {
    currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
    lightboxImage.src = galleryImages[currentImageIndex];
});

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('active')) return;
    
    if (e.key === 'Escape') {
        closeLightbox();
    } else if (e.key === 'ArrowLeft') {
        currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
        lightboxImage.src = galleryImages[currentImageIndex];
    } else if (e.key === 'ArrowRight') {
        currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
        lightboxImage.src = galleryImages[currentImageIndex];
    }
});

// ===================================
// CONTACT FORM SUBMISSION
// ===================================
const contactForm = document.getElementById('contact-form');
const formSuccess = document.getElementById('form-success');

contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Get form data
    const formData = {
        name: document.getElementById('name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value,
        message: document.getElementById('message').value
    };
    
    // Here you would normally send the data to a backend endpoint
    // For now, we'll simulate a successful submission
    
    try {
        // Simulate API call
        // await fetch('/api/contact', {
        //     method: 'POST',
        //     headers: {
        //         'Content-Type': 'application/json',
        //     },
        //     body: JSON.stringify(formData)
        // });
        
        // Show success message
        contactForm.style.display = 'none';
        formSuccess.classList.add('active');
        
        // Reset form after 5 seconds
        setTimeout(() => {
            contactForm.reset();
            contactForm.style.display = 'block';
            formSuccess.classList.remove('active');
        }, 5000);
        
        console.log('Form submitted:', formData);
        
    } catch (error) {
        console.error('Error submitting form:', error);
        alert('Hubo un error al enviar el formulario. Por favor, intenta nuevamente.');
    }
});

// ===================================
// SCROLL ANIMATIONS (FADE IN)
// ===================================
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe sections for fade-in animation
document.querySelectorAll('.split-section, .amenidades-section, .precios-section, .galeria-section, .contacto-section').forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(30px)';
    section.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
    observer.observe(section);
});

// ===================================
// PRICING BUTTONS
// ===================================
const pricingButtons = document.querySelectorAll('.pricing-btn');

pricingButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        // Scroll to contact section
        const contactSection = document.getElementById('contacto');
        const offsetTop = contactSection.offsetTop - 80;
        window.scrollTo({
            top: offsetTop,
            behavior: 'smooth'
        });
    });
});

// ===================================
// PARALLAX EFFECT FOR HERO
// ===================================
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero');
    
    if (hero && scrolled < window.innerHeight) {
        hero.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
});

// ===================================
// MOBILE MENU TOGGLE (if needed)
// ===================================
// This is a placeholder for mobile menu functionality
// You can expand this if you want to add a hamburger menu for mobile

const createMobileMenu = () => {
    const navbarContainer = document.querySelector('.navbar-container');
    const navbarMenu = document.querySelector('.navbar-menu');
    
    // Check if we're on mobile
    if (window.innerWidth <= 768) {
        // Add mobile menu button if it doesn't exist
        if (!document.querySelector('.mobile-menu-btn')) {
            const menuBtn = document.createElement('button');
            menuBtn.className = 'mobile-menu-btn';
            menuBtn.innerHTML = '☰';
            menuBtn.style.cssText = `
                display: block;
                background: none;
                border: none;
                color: white;
                font-size: 2rem;
                cursor: pointer;
            `;
            
            menuBtn.addEventListener('click', () => {
                navbarMenu.style.display = navbarMenu.style.display === 'flex' ? 'none' : 'flex';
                navbarMenu.style.flexDirection = 'column';
                navbarMenu.style.position = 'absolute';
                navbarMenu.style.top = '100%';
                navbarMenu.style.left = '0';
                navbarMenu.style.width = '100%';
                navbarMenu.style.backgroundColor = 'rgba(26, 35, 50, 0.98)';
                navbarMenu.style.padding = '2rem';
            });
            
            navbarContainer.appendChild(menuBtn);
        }
    }
};

// Initialize mobile menu on load and resize
window.addEventListener('load', createMobileMenu);
window.addEventListener('resize', createMobileMenu);

// ===================================
// CONSOLE MESSAGE
// ===================================
console.log('%c🏡 Bella Vista - Premium Real Estate Website', 'color: #c9a961; font-size: 20px; font-weight: bold;');
console.log('%cVive la comodidad que mereces', 'color: #0d3d4d; font-size: 14px;');
