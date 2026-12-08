
// ==================================================
// SUPERMARKET SALES ANALYSIS
// MAIN JAVASCRIPT
// ==================================================


// ==================================================
// 1. MOBILE NAVIGATION
// ==================================================

document.addEventListener("DOMContentLoaded", function () {

    const menuToggle = document.querySelector(".menu-toggle");

    const navbarMenu = document.querySelector(".navbar-menu");


    if (menuToggle && navbarMenu) {

        menuToggle.addEventListener("click", function () {

            const isOpen = navbarMenu.classList.toggle("is-open");

            menuToggle.setAttribute(
                "aria-expanded",
                isOpen.toString()
            );

            menuToggle.setAttribute(
                "aria-label",
                isOpen
                    ? "Close navigation menu"
                    : "Open navigation menu"
            );

        });


        // Close the menu when a navigation link is selected.

        const navigationLinks = navbarMenu.querySelectorAll("a");

        navigationLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                navbarMenu.classList.remove("is-open");

                menuToggle.setAttribute(
                    "aria-expanded",
                    "false"
                );

                menuToggle.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );

            });

        });


        // Close the menu when the user presses Escape.

        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {

                navbarMenu.classList.remove("is-open");

                menuToggle.setAttribute(
                    "aria-expanded",
                    "false"
                );

                menuToggle.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );

            }

        });

    }


    // ==================================================
    // 2. IMAGE LIGHTBOX
    // ==================================================

    const lightboxButtons = document.querySelectorAll(
        ".lightbox-trigger"
    );


    let lightbox = null;

    let previouslyFocusedElement = null;


    function closeLightbox() {

        if (!lightbox) {
            return;
        }

        lightbox.remove();

        lightbox = null;


        // Restore focus to the original chart button.

        if (previouslyFocusedElement) {

            previouslyFocusedElement.focus();

            previouslyFocusedElement = null;

        }

    }


    function openLightbox(imageSource, imageAlt) {

        // Close an existing lightbox if necessary.

        if (lightbox) {

            lightbox.remove();

        }


        // Remember the element that opened the lightbox.

        previouslyFocusedElement = document.activeElement;


        // Create the overlay.

        lightbox = document.createElement("div");

        lightbox.className = "lightbox-overlay";

        lightbox.setAttribute("role", "dialog");

        lightbox.setAttribute("aria-modal", "true");

        lightbox.setAttribute(
            "aria-label",
            "Enlarged chart image"
        );


        // Create the enlarged image.

        const image = document.createElement("img");

        image.src = imageSource;

        image.alt = imageAlt;

        image.className = "lightbox-image";


        // Create the close button.

        const closeButton = document.createElement("button");

        closeButton.type = "button";

        closeButton.className = "lightbox-close";

        closeButton.textContent = "Close";

        closeButton.setAttribute(
            "aria-label",
            "Close enlarged image"
        );


        // Add elements to the overlay.

        lightbox.appendChild(image);

        lightbox.appendChild(closeButton);


        // Add the overlay to the page.

        document.body.appendChild(lightbox);


        // Prevent background scrolling.

        document.body.style.overflow = "hidden";


        // Close using the close button.

        closeButton.addEventListener("click", function () {

            closeLightbox();

            document.body.style.overflow = "";

        });


        // Close when clicking outside the image.

        lightbox.addEventListener("click", function (event) {

            if (event.target === lightbox) {

                closeLightbox();

                document.body.style.overflow = "";

            }

        });


        // Close using the Escape key.

        function handleEscape(event) {

            if (event.key === "Escape" && lightbox) {

                closeLightbox();

                document.body.style.overflow = "";

                document.removeEventListener(
                    "keydown",
                    handleEscape
                );

            }

        }


        document.addEventListener(
            "keydown",
            handleEscape
        );


        // Give the close button keyboard focus.

        closeButton.focus();

    }


    // Attach the lightbox to every chart button.

    lightboxButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const imageSource = button.dataset.lightboxSrc;

            const imageAlt = button.dataset.lightboxAlt;


            if (imageSource) {

                openLightbox(imageSource, imageAlt || "Enlarged chart");

            }

        });

    });


});
