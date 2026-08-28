document.addEventListener("DOMContentLoaded", function () {

    const menuButton = document.getElementById("mobile-menu-button");
    const mobileNav = document.getElementById("mobile-nav");

    if (menuButton && mobileNav) {

        menuButton.addEventListener("click", function () {

            const isOpen = mobileNav.classList.toggle("open");

            menuButton.setAttribute(
                "aria-expanded",
                isOpen ? "true" : "false"
            );

        });

    }

});