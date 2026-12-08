
/* =====================================================
   DJANGO CSRF TOKEN SYNCHRONISATION
   Keeps POST forms valid when Django rotates the CSRF
   cookie after login/logout or when an old page is open.
===================================================== */

function getCookie(name) {
    const prefix = name + "=";
    const cookies = document.cookie ? document.cookie.split(";") : [];

    for (let cookie of cookies) {
        cookie = cookie.trim();

        if (cookie.indexOf(prefix) === 0) {
            return decodeURIComponent(
                cookie.substring(prefix.length)
            );
        }
    }

    return null;
}

function syncCsrfTokens() {
    const token = getCookie("csrftoken");

    if (!token) {
        return;
    }

    document
        .querySelectorAll(
            'form[method="post"] input[name="csrfmiddlewaretoken"]'
        )
        .forEach(function (input) {
            input.value = token;
        });
}

/* Sync immediately and whenever a form is submitted. */
document.addEventListener(
    "DOMContentLoaded",
    function () {
        syncCsrfTokens();

        document
            .querySelectorAll('form[method="post"]')
            .forEach(function (form) {
                form.addEventListener(
                    "submit",
                    function () {
                        syncCsrfTokens();
                    },
                    true
                );
            }
        );
    }
);

document.addEventListener('DOMContentLoaded', function () {

    /* =====================================================
       MOBILE NAVIGATION
    ===================================================== */

    const menuToggle = document.getElementById('menuToggle');
    const navLinks = document.getElementById('navLinks');
    const dropdownToggle = document.getElementById('packageDropdownToggle');
    const dropdownMenu = document.getElementById('packageDropdown');

    if (menuToggle && navLinks) {
        menuToggle.addEventListener('click', function () {
            const isOpen = navLinks.classList.toggle('active');

            menuToggle.textContent = isOpen ? '✕' : '☰';
            menuToggle.setAttribute('aria-expanded', String(isOpen));
        });
    }


    /* =====================================================
       PACKAGE DROPDOWN
    ===================================================== */

    if (dropdownToggle && dropdownMenu) {

        dropdownToggle.addEventListener('click', function (event) {
            event.stopPropagation();

            const isOpen = dropdownMenu.classList.toggle('active');

            dropdownToggle.classList.toggle('active', isOpen);
            dropdownToggle.setAttribute(
                'aria-expanded',
                String(isOpen)
            );
        });

        document.addEventListener('click', function (event) {

            if (
                !dropdownToggle.contains(event.target) &&
                !dropdownMenu.contains(event.target)
            ) {
                dropdownMenu.classList.remove('active');
                dropdownToggle.classList.remove('active');

                dropdownToggle.setAttribute(
                    'aria-expanded',
                    'false'
                );
            }
        });
    }


    /* =====================================================
       CLOSE MOBILE MENU AFTER CLICKING A LINK
    ===================================================== */

    document.querySelectorAll('#navLinks a').forEach(function (link) {

        link.addEventListener('click', function () {

            if (
                window.innerWidth <= 850 &&
                navLinks &&
                menuToggle
            ) {
                navLinks.classList.remove('active');

                menuToggle.textContent = '☰';

                menuToggle.setAttribute(
                    'aria-expanded',
                    'false'
                );
            }
        });
    });


    /* =====================================================
       DEMO SEARCH FORMS
       This does NOT affect Django login/register forms.
    ===================================================== */

    document.querySelectorAll('form[data-demo]:not([data-real-booking])').forEach(function (form) {

        form.addEventListener('submit', function (event) {

            event.preventDefault();

            const destination = form.querySelector(
                'input[name="destination"]'
            );

            if (
                destination &&
                destination.value.trim()
            ) {

                const base =
                    location.pathname.includes('/packages/') ||
                    location.pathname.includes('/auth/') ||
                    location.pathname.includes('/blog/') ||
                    location.pathname.includes('/booking/') ||
                    location.pathname.includes('/user/')
                        ? '../'
                        : '';

                window.location.href =
                    base + 'packages/all-packages.html';

            } else {

                alert('Please enter a destination.');
            }
        });
    });


    /* =====================================================
       PACKAGE SEARCH
    ===================================================== */

    const packageSearch =
        document.getElementById('packageSearch');

    if (packageSearch) {

        packageSearch.addEventListener('input', function () {

            const searchText =
                packageSearch.value
                    .toLowerCase()
                    .trim();

            document
                .querySelectorAll('[data-package]')
                .forEach(function (card) {

                    const packageText =
                        card.innerText.toLowerCase();

                    card.style.display =
                        packageText.includes(searchText)
                            ? ''
                            : 'none';
                });
        });
    }

});


/* =====================================================
   ROAMORA ACCOUNT PROFILE INTERACTIONS
===================================================== */

document.addEventListener('DOMContentLoaded', function () {

    const profileForm =
        document.getElementById('profileForm');

    const toast =
        document.getElementById('toast');


    const avatarInput = document.getElementById('avatar');
    if (avatarInput) {
        avatarInput.addEventListener('change', function () {
            const file = avatarInput.files && avatarInput.files[0];
            if (!file) return;
            if (!file.type.startsWith('image/')) {
                alert('Please choose a valid image file.');
                avatarInput.value = '';
                return;
            }
            const previewUrl = URL.createObjectURL(file);
            document.querySelectorAll('.profile-avatar-image, .account-avatar-image').forEach(function (image) {
                image.src = previewUrl;
            });
        });
    }

    /*
     IMPORTANT:

     This profile form section still prevents submission.

     If profileForm is a real Django form that should save
     data to the database, remove this entire submit listener.

     For now it is kept only as UI behavior.
    */

    if (profileForm && profileForm.method.toLowerCase() !== 'post') {

        profileForm.addEventListener(
            'submit',
            function (event) {

                event.preventDefault();

                if (!profileForm.checkValidity()) {

                    profileForm.reportValidity();

                    return;
                }

                if (toast) {

                    toast.classList.add('show');

                    setTimeout(
                        function () {

                            toast.classList.remove('show');

                        },
                        2800
                    );
                }
            }
        );
    }


    /* Favourite remove animation */

    document
        .querySelectorAll('.fav-remove')
        .forEach(function (button) {

            button.addEventListener(
                'click',
                function () {

                    const card =
                        button.closest(
                            '.favourite-card'
                        );

                    if (card) {

                        card.style.transition =
                            'opacity .25s ease, transform .25s ease';

                        card.style.opacity = '0';

                        card.style.transform =
                            'scale(.96)';

                        setTimeout(
                            function () {

                                card.remove();

                            },
                            250
                        );
                    }
                }
            );
        });

});


/* =====================================================
   ROAMORA BLOG FILTERS AND SEARCH
===================================================== */

document.addEventListener('DOMContentLoaded', function () {

    const filters =
        document.getElementById('blogFilters');

    const search =
        document.getElementById('blogSearch');

    const grid =
        document.getElementById('blogGrid');

    const empty =
        document.getElementById('blogEmpty');


    if (!grid) {
        return;
    }


    let active = 'all';


    const cards =
        Array.from(
            grid.querySelectorAll('.blog-card')
        );


    function updateBlog() {

        const q =
            search
                ? search.value
                    .toLowerCase()
                    .trim()
                : '';

        let visible = 0;


        cards.forEach(function (card) {

            const category =
                card.dataset.category || '';

            const matchesCategory =
                active === 'all' ||
                category
                    .split(' ')
                    .includes(active);

            const matchesSearch =
                !q ||
                card.innerText
                    .toLowerCase()
                    .includes(q);

            const show =
                matchesCategory &&
                matchesSearch;


            card.style.display =
                show
                    ? ''
                    : 'none';


            if (show) {
                visible++;
            }
        });


        if (empty) {

            empty.style.display =
                visible
                    ? 'none'
                    : 'block';
        }
    }


    if (filters) {

        filters.addEventListener(
            'click',
            function (e) {

                const button =
                    e.target.closest(
                        'button[data-filter]'
                    );

                if (!button) {
                    return;
                }


                active =
                    button.dataset.filter;


                filters
                    .querySelectorAll('button')
                    .forEach(function (b) {

                        b.classList.toggle(
                            'active',
                            b === button
                        );
                    });


                updateBlog();
            }
        );
    }


    if (search) {

        search.addEventListener(
            'input',
            updateBlog
        );
    }

});


/* =====================================================
   ROAMORA UI INTERACTIONS
===================================================== */

document.addEventListener('DOMContentLoaded', function () {


    /* =================================================
       POPULAR DESTINATION SLIDER
    ================================================= */

    document
        .querySelectorAll('.destination-slider')
        .forEach(function (slider) {

            const track =
                slider.querySelector(
                    '.destination-track'
                );

            const prev =
                slider.querySelector(
                    '.dest-scroll-btn.prev'
                );

            const next =
                slider.querySelector(
                    '.dest-scroll-btn.next'
                );


            if (!track) {
                return;
            }


            const amount = function () {

                return Math.max(
                    260,
                    track.clientWidth * 0.78
                );
            };


            if (prev) {

                prev.addEventListener(
                    'click',
                    function () {

                        track.scrollBy({
                            left: -amount(),
                            behavior: 'smooth'
                        });
                    }
                );
            }


            if (next) {

                next.addEventListener(
                    'click',
                    function () {

                        track.scrollBy({
                            left: amount(),
                            behavior: 'smooth'
                        });
                    }
                );
            }

        });


    /* =================================================
       SHOW MORE PACKAGES
    ================================================= */

    const moreButton =
        document.getElementById(
            'showMorePackages'
        );


    if (moreButton) {

        let expanded = false;


        moreButton.addEventListener(
            'click',
            function () {

                expanded = !expanded;


                document
                    .querySelectorAll(
                        '.package-extra'
                    )
                    .forEach(function (card) {

                        card.style.display =
                            expanded
                                ? ''
                                : 'none';
                    });


                moreButton.innerHTML =
                    expanded
                        ? 'Show Less <i class="fa-solid fa-chevron-up"></i>'
                        : 'Show More <i class="fa-solid fa-chevron-down"></i>';


                if (!expanded) {

                    moreButton.scrollIntoView({
                        behavior: 'smooth',
                        block: 'center'
                    });
                }
            }
        );
    }


    /* =================================================
       ACCOUNT MODAL
    ================================================= */

    const modal =
        document.getElementById(
            'authModal'
        );


    function openAuth(tab) {

        if (!modal) {
            return;
        }


        modal.classList.add('open');

        modal.setAttribute(
            'aria-hidden',
            'false'
        );


        document.body.classList.add(
            'auth-open'
        );


        if (tab) {

            switchAuthTab(tab);
        }
    }


    function closeAuth() {

        if (!modal) {
            return;
        }


        modal.classList.remove('open');

        modal.setAttribute(
            'aria-hidden',
            'true'
        );


        document.body.classList.remove(
            'auth-open'
        );
    }


    function switchAuthTab(tab) {

        if (!modal) {
            return;
        }


        modal
            .querySelectorAll(
                '[data-auth-tab]'
            )
            .forEach(function (btn) {

                btn.classList.toggle(
                    'active',
                    btn.dataset.authTab === tab
                );
            });


        modal
            .querySelectorAll(
                '[data-auth-panel]'
            )
            .forEach(function (panel) {

                panel.classList.toggle(
                    'active',
                    panel.dataset.authPanel === tab
                );
            });
    }


    /* Open modal */

    document
        .querySelectorAll(
            '.auth-trigger'
        )
        .forEach(function (btn) {

            btn.addEventListener(
                'click',
                function (e) {

                    e.preventDefault();

                    openAuth('login');
                }
            );
        });


    if (modal) {


        /* Close modal */

        modal
            .querySelectorAll(
                '[data-auth-close]'
            )
            .forEach(function (el) {

                el.addEventListener(
                    'click',
                    closeAuth
                );
            });


        /* Switch Login / Register tabs */

        modal
            .querySelectorAll(
                '[data-auth-tab]'
            )
            .forEach(function (btn) {

                btn.addEventListener(
                    'click',
                    function () {

                        switchAuthTab(
                            btn.dataset.authTab
                        );
                    }
                );
            });


        /*
        ==================================================

        IMPORTANT DJANGO AUTH FIX

        DO NOT add a submit event listener here.

        Previously this code did:

            e.preventDefault();
            alert(...);

        That stopped Django Login and Register.

        Now forms submit naturally to Django.

        ==================================================
        */

    }


    /* ESC closes modal */

    document.addEventListener(
        'keydown',
        function (e) {

            if (
                e.key === 'Escape'
            ) {
                closeAuth();
            }
        }
    );

});

/* =====================================================
   ALL PACKAGES: SHOW MORE / SHOW LESS
===================================================== */
document.addEventListener('DOMContentLoaded', function () {
    const cards = Array.from(document.querySelectorAll('#packageGrid .package-card'));
    const button = document.getElementById('packageShowMore');
    const wrap = document.getElementById('packageShowMoreWrap');
    const initialCount = 6;
    let expanded = false;

    function updateCards() {
        cards.forEach(function (card, index) {
            const hiddenBySearch = card.dataset.searchHidden === 'true';
            card.classList.toggle('package-extra-hidden', !expanded && index >= initialCount);
            card.style.display = hiddenBySearch ? 'none' : '';
        });
        if (wrap) wrap.style.display = cards.length > initialCount ? 'flex' : 'none';
        if (button && cards.length > initialCount) {
            button.innerHTML = expanded
                ? 'Show Less <i class="fa-solid fa-arrow-up"></i>'
                : 'Show More <i class="fa-solid fa-arrow-down"></i>';
        }
    }

    if (button) {
        button.addEventListener('click', function () {
            expanded = !expanded;
            updateCards();
        });
    }
    updateCards();

    const search = document.getElementById('packageSearch');
    if (search) {
        search.addEventListener('input', function () {
            const term = search.value.toLowerCase().trim();
            cards.forEach(function (card) {
                card.dataset.searchHidden = (!card.innerText.toLowerCase().includes(term)).toString();
            });
            if (term) expanded = true;
            updateCards();
        });
    }
});
