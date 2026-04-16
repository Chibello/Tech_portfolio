// Interactive hover effects
document.addEventListener('DOMContentLoaded', function() {
    // Magnetic buttons
    const magneticBtns = document.querySelectorAll('.magnetic-btn');
    magneticBtns.forEach(btn => {
        btn.addEventListener('mousemove', function(e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const angleX = (y - centerY) / centerY;
            const angleY = (x - centerX) / centerX;

            this.style.setProperty('--tx', `${angleY * 5}px`);
            this.style.setProperty('--ty', `${angleX * 5}px`);
        });

        btn.addEventListener('mouseleave', function() {
            this.style.setProperty('--tx', '0px');
            this.style.setProperty('--ty', '0px');
        });
    });

    // Parallax scrolling
    window.addEventListener('scroll', function() {
        const scrolled = window.pageYOffset;
        const parallaxElements = document.querySelectorAll('.parallax');

        parallaxElements.forEach(element => {
            const speed = element.dataset.speed || 0.5;
            element.style.transform = `translateY(${scrolled * speed}px)`;
        });
    });

    // Random animations on elements
    const animatedElements = document.querySelectorAll('.random-animate');
    animatedElements.forEach(element => {
        const animations = ['bounce', 'pulse', 'wobble', 'tada', 'jello'];
        const randomAnimation = animations[Math.floor(Math.random() * animations.length)];

        element.addEventListener('mouseenter', function() {
            this.classList.add(randomAnimation);
        });

        element.addEventListener('animationend', function() {
            this.classList.remove(randomAnimation);
        });
    });

    // Staggered animations for lists
    function staggerAnimation(elements, animationClass, delay = 100) {
        elements.forEach((element, index) => {
            setTimeout(() => {
                element.classList.add(animationClass);
            }, index * delay);
        });
    }

    // Apply staggered animation to skill bars
    const skillBars = document.querySelectorAll('.skill-progress');
    if (skillBars.length > 0) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    staggerAnimation(skillBars, 'animate__animated', 200);
                    observer.unobserve(entry.target);
                }
            });
        });

        observer.observe(document.getElementById('skills'));
    }

    // Text reveal animation
    function revealText(element) {
        const text = element.textContent;
        element.textContent = '';

        for (let i = 0; i < text.length; i++) {
            setTimeout(() => {
                element.textContent += text[i];
            }, i * 100);
        }
    }

    // Apply text reveal to elements with class 'reveal-text'
    document.querySelectorAll('.reveal-text').forEach(element => {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    revealText(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        });

        observer.observe(element);
    });

    // Interactive background particles
    function createInteractiveParticles() {
        const container = document.getElementById('interactive-particles');
        if (!container) return;

        for (let i = 0; i < 20; i++) {
            const particle = document.createElement('div');
            particle.className = 'interactive-particle';
            particle.style.left = `${Math.random() * 100}%`;
            particle.style.top = `${Math.random() * 100}%`;
            particle.style.animationDuration = `${Math.random() * 10 + 5}s`;
            container.appendChild(particle);
        }

        // Make particles interactive
        document.addEventListener('mousemove', function(e) {
            const particles = document.querySelectorAll('.interactive-particle');
            particles.forEach(particle => {
                const rect = particle.getBoundingClientRect();
                const particleX = rect.left + rect.width / 2;
                const particleY = rect.top + rect.height / 2;

                const distance = Math.sqrt(
                    Math.pow(e.clientX - particleX, 2) +
                    Math.pow(e.clientY - particleY, 2)
                );

                if (distance < 100) {
                    const angle = Math.atan2(
                        e.clientY - particleY,
                        e.clientX - particleX
                    );

                    particle.style.transform = `translate(${Math.cos(angle) * 10}px, ${Math.sin(angle) * 10}px)`;
                }
            });
        });
    }

    createInteractiveParticles();
});