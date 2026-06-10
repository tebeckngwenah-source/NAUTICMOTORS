// static/js/main.js

document.addEventListener('DOMContentLoaded', function () {

  // ─────────────────────────────────────────
  // MOBILE MENU
  // ─────────────────────────────────────────
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const mobileMenu = document.getElementById('mobileMenu');
  const mobileOverlay = document.getElementById('mobileOverlay');
  const mobileCloseBtn = document.getElementById('mobileCloseBtn');

  function openMobileMenu() {
    mobileMenu.classList.add('open');
    mobileOverlay.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function closeMobileMenu() {
    mobileMenu.classList.remove('open');
    mobileOverlay.classList.remove('open');
    document.body.style.overflow = '';
  }

  if (mobileMenuBtn) mobileMenuBtn.addEventListener('click', openMobileMenu);
  if (mobileCloseBtn) mobileCloseBtn.addEventListener('click', closeMobileMenu);
  if (mobileOverlay) mobileOverlay.addEventListener('click', closeMobileMenu);

  // ─────────────────────────────────────────
  // MOBILE ACCORDION (brand sub-links)
  // ─────────────────────────────────────────
  const accordionBtns = document.querySelectorAll('[data-accordion]');
  accordionBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const target = document.getElementById(btn.dataset.accordion);
      if (target) {
        target.classList.toggle('hidden');
        const icon = btn.querySelector('.acc-icon');
        if (icon) icon.style.transform = target.classList.contains('hidden')
          ? 'rotate(0deg)' : 'rotate(180deg)';
      }
    });
  });

  // ─────────────────────────────────────────
  // STICKY HEADER SHADOW
  // ─────────────────────────────────────────
  const header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 10) {
        header.style.boxShadow = '0 4px 24px rgba(0,0,0,0.12)';
      } else {
        header.style.boxShadow = '0 2px 20px rgba(0,0,0,0.08)';
      }
    });
  }

  // ─────────────────────────────────────────
  // AUTO-DISMISS MESSAGES (Django messages)
  // ─────────────────────────────────────────
  const alerts = document.querySelectorAll('.auto-dismiss');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity 0.5s';
      alert.style.opacity = '0';
      setTimeout(function () { alert.remove(); }, 500);
    }, 5000);
  });

  // ─────────────────────────────────────────
  // FILTER SIDEBAR MOBILE TOGGLE
  // ─────────────────────────────────────────
  const filterToggleBtn = document.getElementById('filterToggleBtn');
  const filterSidebar = document.getElementById('filterSidebar');

  if (filterToggleBtn && filterSidebar) {
    filterToggleBtn.addEventListener('click', function () {
      filterSidebar.classList.toggle('mobile-open');
      const isOpen = filterSidebar.classList.contains('mobile-open');
      filterToggleBtn.textContent = isOpen ? '✕ Hide Filters' : '⚙ Show Filters';
    });
  }

  // ─────────────────────────────────────────
  // HP RANGE DISPLAY
  // ─────────────────────────────────────────
  const hpRange = document.getElementById('hpRange');
  const hpDisplay = document.getElementById('hpDisplay');
  if (hpRange && hpDisplay) {
    hpRange.addEventListener('input', function () {
      hpDisplay.textContent = this.value + ' HP';
    });
  }

  // ─────────────────────────────────────────
  // IMAGE GALLERY (Product detail)
  // ─────────────────────────────────────────
  const mainImage = document.getElementById('mainProductImage');
  const thumbs = document.querySelectorAll('.gallery-thumb');

  thumbs.forEach(function (thumb) {
    thumb.addEventListener('click', function () {
      if (mainImage) {
        mainImage.src = this.dataset.full;
        mainImage.alt = this.alt;
      }
      thumbs.forEach(function (t) { t.classList.remove('active'); });
      this.classList.add('active');
    });
  });

  // ─────────────────────────────────────────
  // SMOOTH SCROLL for anchor links
  // ─────────────────────────────────────────
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // ─────────────────────────────────────────
  // FILTER FORM - auto submit on change
  // ─────────────────────────────────────────
  const filterForm = document.getElementById('filterForm');
  if (filterForm) {
    const autoSubmitInputs = filterForm.querySelectorAll(
      'input[type="checkbox"], select'
    );
    autoSubmitInputs.forEach(function (input) {
      input.addEventListener('change', function () {
        filterForm.submit();
      });
    });
  }

  // ─────────────────────────────────────────
  // ORDER FORM - simple validation
  // ─────────────────────────────────────────
  const orderForm = document.getElementById('orderForm');
  if (orderForm) {
    orderForm.addEventListener('submit', function (e) {
      const required = orderForm.querySelectorAll('[required]');
      let valid = true;
      required.forEach(function (field) {
        if (!field.value.trim()) {
          field.style.borderColor = '#ef4444';
          valid = false;
        } else {
          field.style.borderColor = '';
        }
      });
      if (!valid) {
        e.preventDefault();
        const firstError = orderForm.querySelector('[required]:placeholder-shown');
        if (firstError) firstError.scrollIntoView({ behavior: 'smooth' });
      } else {
        const submitBtn = orderForm.querySelector('[type="submit"]');
        if (submitBtn) {
          submitBtn.innerHTML = '<span class="spinner"></span> Placing Order...';
          submitBtn.disabled = true;
        }
      }
    });
  }

  // ─────────────────────────────────────────
  // ANIMATE elements on scroll (IntersectionObserver)
  // ─────────────────────────────────────────
  const animateEls = document.querySelectorAll('.animate-on-scroll');
  if ('IntersectionObserver' in window && animateEls.length) {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('animate-fade-up');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    animateEls.forEach(function (el) { observer.observe(el); });
  }

});