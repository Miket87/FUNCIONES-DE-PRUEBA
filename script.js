/* ═══════════════════════════════════════════════════════════════
   BELLA VISTA — Premium Real Estate
   Interaction Logic
   ═══════════════════════════════════════════════════════════════ */

(function () {
  'use strict';

  /* ── DOM References ──────────────────────────────────────── */
  const loader       = document.getElementById('loader');
  const heroVideo    = document.getElementById('heroVideo');
  const btnSound     = document.getElementById('btnSound');
  const btnSkip      = document.getElementById('btnSkip');
  const navbar       = document.getElementById('navbar');
  const navToggle    = document.getElementById('navToggle');
  const navMenu      = document.getElementById('navMenu');
  const floatingCTA  = document.getElementById('floatingCTA');
  const arqImage     = document.getElementById('arqImage');
  const arqBadge     = document.getElementById('arqBadgeText');
  const arqCards     = document.querySelectorAll('.arq__card');
  const galleryItems = document.querySelectorAll('.gallery__item');
  const lightbox     = document.getElementById('lightbox');
  const lightboxImg  = document.getElementById('lightboxImg');
  const lightboxCounter = document.getElementById('lightboxCounter');
  const contactForm  = document.getElementById('contactForm');
  const formSuccess  = document.getElementById('formSuccess');
  const formError    = document.getElementById('formError');

  /* ── Gallery image sources ───────────────────────────────── */
  const galleryImages = [];
  galleryItems.forEach(function (item) {
    var img = item.querySelector('img');
    if (img) galleryImages.push(img.src);
  });
  let currentLightboxIndex = 0;

  /* ═══════════════════════════════════════════════════════════
     1. LOADER
     ═══════════════════════════════════════════════════════════ */
  function hideLoader() {
    loader.classList.add('is-hidden');
  }

  // Hide loader after 2.5 seconds
  setTimeout(hideLoader, 2500);

  // Fallback: also hide on window load
  window.addEventListener('load', function () {
    setTimeout(hideLoader, 500);
  });

  /* ═══════════════════════════════════════════════════════════
     2. HERO VIDEO CONTROLS
     ═══════════════════════════════════════════════════════════ */
  let isMuted = true;

  btnSound.addEventListener('click', function () {
    isMuted = !isMuted;
    heroVideo.muted = isMuted;
    btnSound.innerHTML = isMuted
      ? '<span class="btn__icon-sound">&#9835;</span> Activar Sonido'
      : '<span class="btn__icon-sound">&#9835;</span> Silenciar';
  });

  btnSkip.addEventListener('click', function () {
    var concepto = document.getElementById('concepto');
    if (concepto) {
      concepto.scrollIntoView({ behavior: 'smooth' });
    }
  });

  /* ═══════════════════════════════════════════════════════════
     3. STICKY NAVBAR
     ═══════════════════════════════════════════════════════════ */
  let lastScroll = 0;

  function handleNavbarScroll() {
    var scrollY = window.pageYOffset || document.documentElement.scrollTop;

    // Add scrolled state
    if (scrollY > 80) {
      navbar.classList.add('is-scrolled');
    } else {
      navbar.classList.remove('is-scrolled');
    }

    // Show floating CTA after hero
    if (scrollY > window.innerHeight * 0.8) {
      floatingCTA.classList.add('is-visible');
    } else {
      floatingCTA.classList.remove('is-visible');
    }

    lastScroll = scrollY;
  }

  window.addEventListener('scroll', handleNavbarScroll, { passive: true });

  /* ── Active nav link tracking ────────────────────────────── */
  var navLinks = document.querySelectorAll('.navbar__link');
  var sections = document.querySelectorAll('section[id]');

  function updateActiveNav() {
    var scrollY = window.pageYOffset;
    var offset = 150;

    sections.forEach(function (section) {
      var top = section.offsetTop - offset;
      var height = section.offsetHeight;
      var id = section.getAttribute('id');

      if (scrollY >= top && scrollY < top + height) {
        navLinks.forEach(function (link) {
          link.classList.remove('is-active');
          if (link.getAttribute('href') === '#' + id) {
            link.classList.add('is-active');
          }
        });
      }
    });
  }

  window.addEventListener('scroll', updateActiveNav, { passive: true });

  /* ── Mobile menu toggle ──────────────────────────────────── */
  navToggle.addEventListener('click', function () {
    var isOpen = navMenu.classList.toggle('is-open');
    navToggle.classList.toggle('is-open');
    navToggle.setAttribute('aria-expanded', isOpen);
    document.body.style.overflow = isOpen ? 'hidden' : '';
  });

  // Close mobile menu on link click
  navLinks.forEach(function (link) {
    link.addEventListener('click', function () {
      navMenu.classList.remove('is-open');
      navToggle.classList.remove('is-open');
      navToggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    });
  });

  /* ═══════════════════════════════════════════════════════════
     4. SCROLL REVEAL ANIMATIONS
     ═══════════════════════════════════════════════════════════ */
  var revealElements = document.querySelectorAll('.reveal, .reveal-left, .reveal-right');

  if ('IntersectionObserver' in window) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.12,
      rootMargin: '0px 0px -40px 0px'
    });

    revealElements.forEach(function (el) {
      revealObserver.observe(el);
    });
  } else {
    // Fallback: show all
    revealElements.forEach(function (el) {
      el.classList.add('is-visible');
    });
  }

  /* ═══════════════════════════════════════════════════════════
     5. ARQUITECTURA — Interactive Cards
     ═══════════════════════════════════════════════════════════ */
  arqCards.forEach(function (card) {
    card.addEventListener('click', function () {
      // Remove active from all
      arqCards.forEach(function (c) { c.classList.remove('arq__card--active'); });

      // Set active
      card.classList.add('arq__card--active');

      // Update image with fade
      var newSrc = card.getAttribute('data-img');
      var modelName = card.querySelector('.arq__card-title').textContent;

      arqImage.style.opacity = '0';
      setTimeout(function () {
        arqImage.src = newSrc;
        arqImage.style.opacity = '1';
        arqBadge.textContent = modelName;
      }, 300);
    });
  });

  /* ═══════════════════════════════════════════════════════════
     6. GALLERY LIGHTBOX
     ═══════════════════════════════════════════════════════════ */
  function openLightbox(index) {
    currentLightboxIndex = index;
    lightboxImg.src = galleryImages[index];
    lightboxCounter.textContent = (index + 1) + ' / ' + galleryImages.length;
    lightbox.classList.add('is-open');
    lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function nextImage() {
    currentLightboxIndex = (currentLightboxIndex + 1) % galleryImages.length;
    lightboxImg.src = galleryImages[currentLightboxIndex];
    lightboxCounter.textContent = (currentLightboxIndex + 1) + ' / ' + galleryImages.length;
  }

  function prevImage() {
    currentLightboxIndex = (currentLightboxIndex - 1 + galleryImages.length) % galleryImages.length;
    lightboxImg.src = galleryImages[currentLightboxIndex];
    lightboxCounter.textContent = (currentLightboxIndex + 1) + ' / ' + galleryImages.length;
  }

  galleryItems.forEach(function (item) {
    item.addEventListener('click', function () {
      var index = parseInt(item.getAttribute('data-index'), 10);
      openLightbox(index);
    });
  });

  document.querySelector('.lightbox__close').addEventListener('click', closeLightbox);
  document.querySelector('.lightbox__next').addEventListener('click', nextImage);
  document.querySelector('.lightbox__prev').addEventListener('click', prevImage);

  // Close on overlay click
  lightbox.addEventListener('click', function (e) {
    if (e.target === lightbox) closeLightbox();
  });

  // Keyboard navigation
  document.addEventListener('keydown', function (e) {
    if (!lightbox.classList.contains('is-open')) return;

    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowRight') nextImage();
    if (e.key === 'ArrowLeft') prevImage();
  });

  /* ═══════════════════════════════════════════════════════════
     7. CONTACT FORM
     ═══════════════════════════════════════════════════════════ */
  contactForm.addEventListener('submit', function (e) {
    e.preventDefault();

    // Reset states
    formSuccess.hidden = true;
    formError.hidden = true;
    document.querySelectorAll('.form__input').forEach(function (input) {
      input.classList.remove('is-error');
    });

    // Gather values
    var name  = document.getElementById('formName').value.trim();
    var email = document.getElementById('formEmail').value.trim();
    var phone = document.getElementById('formPhone').value.trim();

    // Validate
    var hasError = false;

    if (!name) {
      document.getElementById('formName').classList.add('is-error');
      hasError = true;
    }

    if (!email || !isValidEmail(email)) {
      document.getElementById('formEmail').classList.add('is-error');
      hasError = true;
    }

    if (!phone) {
      document.getElementById('formPhone').classList.add('is-error');
      hasError = true;
    }

    if (hasError) {
      formError.hidden = false;
      return;
    }

    // Prepare data (backend-ready)
    var formData = {
      name: name,
      email: email,
      phone: phone,
      message: document.getElementById('formMessage').value.trim(),
      timestamp: new Date().toISOString()
    };

    // Simulate API call (replace with real endpoint)
    simulateSubmit(formData);
  });

  function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  function simulateSubmit(data) {
    var submitBtn = contactForm.querySelector('button[type="submit"]');
    var originalText = submitBtn.textContent;
    submitBtn.textContent = 'Enviando...';
    submitBtn.disabled = true;

    // Simulate network delay
    setTimeout(function () {
      // In production, replace with:
      // fetch('/api/contact', {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify(data)
      // }).then(res => res.json()).then(handleSuccess).catch(handleError);

      console.log('Form data ready for backend:', data);

      formSuccess.hidden = false;
      contactForm.reset();
      submitBtn.textContent = originalText;
      submitBtn.disabled = false;

      // Auto-hide success after 5s
      setTimeout(function () {
        formSuccess.hidden = true;
      }, 5000);
    }, 1200);
  }

  /* ═══════════════════════════════════════════════════════════
     8. SMOOTH SCROLL (for browsers without native support)
     ═══════════════════════════════════════════════════════════ */
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      var targetId = this.getAttribute('href');
      if (targetId === '#') return;

      var target = document.querySelector(targetId);
      if (target) {
        e.preventDefault();
        var navHeight = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--nav-height'), 10) || 72;
        var targetPosition = target.getBoundingClientRect().top + window.pageYOffset - navHeight;

        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth'
        });
      }
    });
  });

  /* ═══════════════════════════════════════════════════════════
     9. PERFORMANCE — Throttle scroll events
     ═══════════════════════════════════════════════════════════ */
  // The scroll handlers above use passive listeners for performance.
  // IntersectionObserver handles reveal animations efficiently.

  /* ═══════════════════════════════════════════════════════════
     10. INIT — Run on DOM ready
     ═══════════════════════════════════════════════════════════ */
  // Initial scroll check
  handleNavbarScroll();
  updateActiveNav();

})();
