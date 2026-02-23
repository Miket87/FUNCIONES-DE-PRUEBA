/* ═══════════════════════════════════════════════════════════
   BELLA VISTA – Premium Real Estate
   Cinematic Interactions & Animations
   ═══════════════════════════════════════════════════════════ */

(function () {
  'use strict';

  /* ── DOM CACHE ──────────────────────────────────────────── */
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];

  const loader       = $('#loader');
  const hero         = $('#hero');
  const heroVideo    = $('#heroVideo');
  const btnSound     = $('#btnSound');
  const soundIcon    = $('#soundIcon');
  const soundIconOn  = $('#soundIconOn');
  const btnSkip      = $('#btnSkip');
  const navbar       = $('#navbar');
  const navToggle    = $('#navToggle');
  const navLinks     = $('#navLinks');
  const floatingCta  = $('#floatingCta');
  const lightbox     = $('#lightbox');
  const lightboxImg  = $('#lightboxImg');
  const lightboxClose = $('#lightboxClose');
  const lightboxPrev = $('#lightboxPrev');
  const lightboxNext = $('#lightboxNext');
  const contactForm  = $('#contactForm');
  const formSuccess  = $('#formSuccess');

  /* ── STATE ──────────────────────────────────────────────── */
  let isMuted = true;
  let currentLightboxIndex = 0;
  let galleryImages = [];

  /* ═══════════════════════════════════════════════════════════
     1. LOADER
     ═══════════════════════════════════════════════════════════ */
  function initLoader() {
    // Prevent scroll during loader
    document.body.style.overflow = 'hidden';

    setTimeout(() => {
      loader.classList.add('is-hidden');
      document.body.style.overflow = '';
      initNavbar();
    }, 2800);
  }

  /* ═══════════════════════════════════════════════════════════
     2. HERO – Sound & Skip
     ═══════════════════════════════════════════════════════════ */
  function initHero() {
    // Sound toggle
    btnSound.addEventListener('click', () => {
      isMuted = !isMuted;
      heroVideo.muted = isMuted;

      if (isMuted) {
        soundIcon.style.display = '';
        soundIconOn.style.display = 'none';
        btnSound.innerHTML = soundIcon.outerHTML + soundIconOn.outerHTML + ' Activar Sonido';
      } else {
        soundIcon.style.display = 'none';
        soundIconOn.style.display = '';
        btnSound.innerHTML = soundIcon.outerHTML + soundIconOn.outerHTML + ' Silenciar';
      }
    });

    // Skip video → scroll to concepto
    btnSkip.addEventListener('click', () => {
      const target = $('#concepto');
      if (target) {
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  }

  /* ═══════════════════════════════════════════════════════════
     3. NAVBAR
     ═══════════════════════════════════════════════════════════ */
  function initNavbar() {
    navbar.classList.add('is-visible');
  }

  function handleNavbarScroll() {
    const scrollY = window.scrollY;

    // Scrolled state
    if (scrollY > 100) {
      navbar.classList.add('is-scrolled');
    } else {
      navbar.classList.remove('is-scrolled');
    }

    // Floating CTA visibility
    if (scrollY > window.innerHeight * 0.8) {
      floatingCta.classList.add('is-visible');
    } else {
      floatingCta.classList.remove('is-visible');
    }

    // Active nav link
    updateActiveNavLink();
  }

  function updateActiveNavLink() {
    const sections = $$('section[id]');
    const navAnchors = $$('[data-nav]');
    let currentSection = '';

    sections.forEach(section => {
      const top = section.offsetTop - 120;
      if (window.scrollY >= top) {
        currentSection = section.getAttribute('id');
      }
    });

    navAnchors.forEach(a => {
      a.classList.remove('is-active');
      if (a.getAttribute('href') === '#' + currentSection) {
        a.classList.add('is-active');
      }
    });
  }

  // Mobile nav toggle
  function initMobileNav() {
    navToggle.addEventListener('click', () => {
      navToggle.classList.toggle('is-open');
      navLinks.classList.toggle('is-open');
    });

    // Close on link click
    $$('[data-nav]').forEach(link => {
      link.addEventListener('click', () => {
        navToggle.classList.remove('is-open');
        navLinks.classList.remove('is-open');
      });
    });
  }

  /* ═══════════════════════════════════════════════════════════
     4. SCROLL ANIMATIONS
     ═══════════════════════════════════════════════════════════ */
  function initScrollAnimations() {
    const animatedSections = $$('[data-animate]');

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
          }
        });
      },
      {
        threshold: 0.15,
        rootMargin: '0px 0px -50px 0px'
      }
    );

    animatedSections.forEach(section => observer.observe(section));
  }

  /* ═══════════════════════════════════════════════════════════
     5. ARQUITECTURA – Interactive Cards
     ═══════════════════════════════════════════════════════════ */
  function initArquitectura() {
    const cards = $$('.arq__card');
    const image = $('#arqImage');
    const label = $('#arqLabel');

    if (!cards.length || !image) return;

    cards.forEach(card => {
      card.addEventListener('click', () => {
        // Remove active from all
        cards.forEach(c => c.classList.remove('arq__card--active'));
        card.classList.add('arq__card--active');

        const newSrc = card.dataset.img;
        const newLabel = card.dataset.label;

        // Animate image change
        image.classList.add('is-changing');

        setTimeout(() => {
          image.src = newSrc;
          image.alt = newLabel;
          label.textContent = newLabel;

          // Wait for image load
          image.onload = () => {
            image.classList.remove('is-changing');
          };

          // Fallback if cached
          if (image.complete) {
            image.classList.remove('is-changing');
          }
        }, 300);
      });
    });
  }

  /* ═══════════════════════════════════════════════════════════
     6. COUNTER ANIMATION
     ═══════════════════════════════════════════════════════════ */
  function initCounters() {
    const counters = $$('[data-count]');
    let counted = false;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting && !counted) {
            counted = true;
            animateCounters(counters);
          }
        });
      },
      { threshold: 0.5 }
    );

    const countersSection = $('.counters');
    if (countersSection) observer.observe(countersSection);
  }

  function animateCounters(counters) {
    counters.forEach(counter => {
      const target = parseInt(counter.dataset.count, 10);
      const duration = 2000;
      const start = performance.now();

      function update(now) {
        const elapsed = now - start;
        const progress = Math.min(elapsed / duration, 1);

        // Ease out cubic
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(eased * target);

        counter.textContent = current;

        if (progress < 1) {
          requestAnimationFrame(update);
        } else {
          counter.textContent = target;
        }
      }

      requestAnimationFrame(update);
    });
  }

  /* ═══════════════════════════════════════════════════════════
     7. GALLERY LIGHTBOX
     ═══════════════════════════════════════════════════════════ */
  function initGallery() {
    const items = $$('.galeria__item');
    galleryImages = items.map(item => {
      const img = item.querySelector('img');
      return img ? img.src.replace('w=640', 'w=1400') : '';
    });

    items.forEach((item, index) => {
      item.addEventListener('click', () => openLightbox(index));
    });

    lightboxClose.addEventListener('click', closeLightbox);
    lightboxPrev.addEventListener('click', () => navigateLightbox(-1));
    lightboxNext.addEventListener('click', () => navigateLightbox(1));

    // Close on backdrop click
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox) closeLightbox();
    });

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
      if (!lightbox.classList.contains('is-open')) return;
      if (e.key === 'Escape') closeLightbox();
      if (e.key === 'ArrowLeft') navigateLightbox(-1);
      if (e.key === 'ArrowRight') navigateLightbox(1);
    });
  }

  function openLightbox(index) {
    currentLightboxIndex = index;
    lightboxImg.src = galleryImages[index];
    lightbox.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  function navigateLightbox(direction) {
    currentLightboxIndex += direction;
    if (currentLightboxIndex < 0) currentLightboxIndex = galleryImages.length - 1;
    if (currentLightboxIndex >= galleryImages.length) currentLightboxIndex = 0;

    lightboxImg.style.opacity = '0';
    setTimeout(() => {
      lightboxImg.src = galleryImages[currentLightboxIndex];
      lightboxImg.style.opacity = '1';
    }, 200);
  }

  /* ═══════════════════════════════════════════════════════════
     8. CONTACT FORM
     ═══════════════════════════════════════════════════════════ */
  function initContactForm() {
    if (!contactForm) return;

    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      const formData = {
        name: contactForm.name.value.trim(),
        email: contactForm.email.value.trim(),
        phone: contactForm.phone.value.trim(),
        message: contactForm.message.value.trim()
      };

      // Basic validation
      if (!formData.name || !formData.email || !formData.phone) {
        return;
      }

      // Simulate API call (backend-ready structure)
      try {
        // Replace with actual endpoint
        // await fetch('/api/contact', {
        //   method: 'POST',
        //   headers: { 'Content-Type': 'application/json' },
        //   body: JSON.stringify(formData)
        // });

        // Simulate network delay
        await new Promise(resolve => setTimeout(resolve, 800));

        // Show success
        contactForm.style.display = 'none';
        formSuccess.style.display = 'block';
        formSuccess.style.animation = 'fadeInUp 0.6s ease both';

      } catch (error) {
        console.error('Form submission error:', error);
      }
    });
  }

  /* ═══════════════════════════════════════════════════════════
     9. SMOOTH SCROLL (Enhanced)
     ═══════════════════════════════════════════════════════════ */
  function initSmoothScroll() {
    $$('a[href^="#"]').forEach(anchor => {
      anchor.addEventListener('click', (e) => {
        const targetId = anchor.getAttribute('href');
        if (targetId === '#') return;

        const target = $(targetId);
        if (!target) return;

        e.preventDefault();

        const offset = navbar.offsetHeight;
        const targetPosition = target.getBoundingClientRect().top + window.scrollY - offset;

        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth'
        });
      });
    });
  }

  /* ═══════════════════════════════════════════════════════════
     10. PARALLAX SUBTLE EFFECT
     ═══════════════════════════════════════════════════════════ */
  function initParallax() {
    const heroContent = $('.hero__content');

    function onScroll() {
      const scrollY = window.scrollY;
      const heroHeight = hero.offsetHeight;

      if (scrollY < heroHeight) {
        const progress = scrollY / heroHeight;
        heroContent.style.transform = `translateY(${scrollY * 0.3}px)`;
        heroContent.style.opacity = 1 - progress * 1.5;
      }
    }

    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ═══════════════════════════════════════════════════════════
     INIT
     ═══════════════════════════════════════════════════════════ */
  function init() {
    initLoader();
    initHero();
    initMobileNav();
    initScrollAnimations();
    initArquitectura();
    initCounters();
    initGallery();
    initContactForm();
    initSmoothScroll();
    initParallax();

    // Scroll handler (throttled)
    let ticking = false;
    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          handleNavbarScroll();
          ticking = false;
        });
        ticking = true;
      }
    }, { passive: true });
  }

  // Fade-in keyframe for success message
  const style = document.createElement('style');
  style.textContent = `
    @keyframes fadeInUp {
      from { opacity: 0; transform: translateY(20px); }
      to   { opacity: 1; transform: translateY(0); }
    }
  `;
  document.head.appendChild(style);

  // Start
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
