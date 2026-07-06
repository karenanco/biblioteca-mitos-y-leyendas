/* ======================================================================
   Treehouse Mystical Library — Interactivity
   ====================================================================== */

(function () {
  'use strict';

  // ============================================================
  // 1. Book tilt effect — subtle parallax on mouse move
  // ============================================================
  function initBookTilt() {
    const books = document.querySelectorAll('.book');
    if (!books.length || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    books.forEach(function (book) {
      book.addEventListener('mousemove', function (e) {
        const rect = book.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;

        // Calculate tilt (max ±6 degrees)
        const rotateY = ((x - centerX) / centerX) * 4;
        const rotateX = ((centerY - y) / centerY) * 4;

        book.style.transform =
          'translateY(-8px) rotateX(' + rotateX + 'deg) rotateY(' + rotateY + 'deg) scale(1.05)';
      });

      book.addEventListener('mouseleave', function () {
        book.style.transform = '';
      });
    });
  }

  // ============================================================
  // 2. Candle flicker effect on the glow overlay
  // ============================================================
  function initCandleFlicker() {
    var glow = document.querySelector('.candle-glow');
    if (!glow) return;

    var flicker = function () {
      var opacity = 0.06 + Math.random() * 0.04;
      glow.style.opacity = opacity;
      setTimeout(flicker, 100 + Math.random() * 200);
    };
    flicker();
  }

  // ============================================================
  // 3. Smooth scroll for anchor links with offset
  // ============================================================
  function initSmoothScroll() {
    var links = document.querySelectorAll('a[href^="#"]');
    var headerHeight = 80;

    links.forEach(function (link) {
      link.addEventListener('click', function (e) {
        var targetId = link.getAttribute('href');
        if (targetId === '#') return;

        var target = document.querySelector(targetId);
        if (!target) return;

        e.preventDefault();
        var targetPosition = target.getBoundingClientRect().top + window.pageYOffset - headerHeight;

        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth',
        });
      });
    });
  }

  // ============================================================
  // 4. Mystical sparkle particles on hover (bookshelf)
  // ============================================================
  function initSparkles() {
    var containers = document.querySelectorAll('.sparkle-container');
    if (!containers.length || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    containers.forEach(function (container) {
      container.addEventListener('mouseenter', function (e) {
        createSparkles(e, container);
      });
    });
  }

  function createSparkles(e, container) {
    var colors = ['#b8963a', '#d4b060', '#e8dcc8', '#8a7030', '#ffd700'];
    var count = 6;

    for (var i = 0; i < count; i++) {
      var sparkle = document.createElement('div');
      var size = 3 + Math.random() * 4;
      var color = colors[Math.floor(Math.random() * colors.length)];

      sparkle.style.cssText =
        'position: absolute;' +
        'width: ' + size + 'px;' +
        'height: ' + size + 'px;' +
        'border-radius: 50%;' +
        'background: ' + color + ';' +
        'pointer-events: none;' +
        'z-index: 20;' +
        'left: ' + (e.offsetX - size / 2) + 'px;' +
        'top: ' + (e.offsetY - size / 2) + 'px;' +
        'box-shadow: 0 0 4px ' + color + ';' +
        'opacity: 0;';

      container.appendChild(sparkle);

      // Animate
      var angle = Math.random() * Math.PI * 2;
      var distance = 20 + Math.random() * 40;
      var dx = Math.cos(angle) * distance;
      var dy = Math.sin(angle) * distance - 20;

      sparkle.animate(
        [
          { opacity: 1, transform: 'translate(0, 0) scale(0)' },
          { opacity: 0.8, transform: 'translate(' + dx * 0.5 + 'px, ' + dy * 0.5 + 'px) scale(1)' },
          { opacity: 0, transform: 'translate(' + dx + 'px, ' + dy + 'px) scale(0)' },
        ],
        {
          duration: 600 + Math.random() * 400,
          easing: 'ease-out',
        }
      ).onfinish = function () {
        sparkle.remove();
      };
    }
  }

  // ============================================================
  // 5. Initialize everything on DOM ready
  // ============================================================
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      initBookTilt();
      initCandleFlicker();
      initSmoothScroll();
      initSparkles();
    });
  } else {
    initBookTilt();
    initCandleFlicker();
    initSmoothScroll();
    initSparkles();
  }
})();
