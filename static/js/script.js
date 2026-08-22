// ==========================================================
// SHRIVAUTOCARE MAIN JAVASCRIPT
// ==========================================================


// ----------------------------------------------------------
// MOBILE NAVIGATION
// ----------------------------------------------------------

const menuToggle = document.getElementById("menuToggle");
const navMenu = document.getElementById("navMenu");

if (menuToggle && navMenu) {
    menuToggle.addEventListener("click", function () {
        navMenu.classList.toggle("active");
        menuToggle.classList.toggle("active");
    });
}


// Close mobile navigation when a navigation link is clicked
document.querySelectorAll(".nav-link").forEach(function (link) {
    link.addEventListener("click", function () {
        if (navMenu) {
            navMenu.classList.remove("active");
        }

        if (menuToggle) {
            menuToggle.classList.remove("active");
        }
    });
});


// ----------------------------------------------------------
// SCROLL REVEAL ANIMATION
// ----------------------------------------------------------

const revealElements = document.querySelectorAll(".reveal");

if ("IntersectionObserver" in window) {

    const revealObserver = new IntersectionObserver(
        function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("visible");
                    revealObserver.unobserve(entry.target);
                }
            });
        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach(function (element) {
        revealObserver.observe(element);
    });

} else {

    // Fallback for older browsers
    revealElements.forEach(function (element) {
        element.classList.add("visible");
    });

}


// ==========================================================
// VEHICLE HEALTH SCANNER
// ==========================================================

const healthForm = document.getElementById("healthForm");

if (healthForm) {

    healthForm.addEventListener("submit", function (event) {

        // Prevent the form from reloading the page
        event.preventDefault();

        // Read user inputs
        const vehicleType =
            document.getElementById("scannerVehicle").value;

        const km =
            Number(document.getElementById("scannerKm").value);

        const months =
            Number(document.getElementById("scannerService").value);

        const age =
            Number(document.getElementById("scannerAge").value);

        let score = 100;
        const recommendations = [];


        // --------------------------------------------------
        // Mileage calculation
        // --------------------------------------------------

        if (km >= 100000) {

            score -= 20;

            recommendations.push(
                "Complete vehicle inspection is recommended."
            );

        } else if (km >= 60000) {

            score -= 15;

            recommendations.push(
                "Engine and suspension inspection is recommended."
            );

        } else if (km >= 30000) {

            score -= 10;

            recommendations.push(
                "Brake and tyre inspection is recommended."
            );

        } else if (km >= 10000) {

            score -= 5;

        }


        // --------------------------------------------------
        // Last service calculation
        // --------------------------------------------------

        if (months >= 12) {

            score -= 25;

            recommendations.push(
                "Periodic service is overdue."
            );

        } else if (months >= 6) {

            score -= 15;

            recommendations.push(
                "Periodic oil and general service is recommended."
            );

        } else if (months >= 3) {

            score -= 5;

        }


        // --------------------------------------------------
        // Vehicle age calculation
        // --------------------------------------------------

        if (age >= 8) {

            score -= 18;

            recommendations.push(
                "Battery, electrical and safety inspection is recommended."
            );

        } else if (age >= 5) {

            score -= 12;

            recommendations.push(
                "Check battery and major wear components."
            );

        } else if (age >= 3) {

            score -= 6;

        }


        // Keep minimum score at 30
        score = Math.max(score, 30);


        // Default recommendation
        if (recommendations.length === 0) {

            recommendations.push(
                "Your maintenance schedule appears to be in good condition."
            );

            recommendations.push(
                "Continue regular tyre pressure and fluid checks."
            );

        }


        // Additional simple recommendation for bikes
        if (
            vehicleType === "bike" &&
            km >= 10000
        ) {

            recommendations.push(
                "Check chain condition, lubrication and adjustment."
            );

        }


        // --------------------------------------------------
        // Display result
        // --------------------------------------------------

        const result =
            document.getElementById("scannerResult");

        const scoreText =
            document.getElementById("healthScore");

        const healthTitle =
            document.getElementById("healthTitle");

        const recommendationBox =
            document.getElementById("healthRecommendations");

        const healthCircle =
            document.getElementById("healthCircle");


        if (
            !result ||
            !scoreText ||
            !healthTitle ||
            !recommendationBox ||
            !healthCircle
        ) {
            return;
        }


        result.classList.add("active");


        // Animate circle
        healthCircle.style.setProperty(
            "--score",
            `${score * 3.6}deg`
        );


        scoreText.textContent = `${score}%`;


        // Health status text
        if (score >= 85) {

            healthTitle.textContent =
                "Excellent Condition";

        } else if (score >= 70) {

            healthTitle.textContent =
                "Good — Minor Attention";

        } else if (score >= 55) {

            healthTitle.textContent =
                "Service Recommended";

        } else {

            healthTitle.textContent =
                "Maintenance Required";

        }


        recommendationBox.innerHTML = "";


        recommendations.forEach(function (recommendation) {

            const item =
                document.createElement("div");

            item.className =
                "recommendation-item";

            item.textContent =
                recommendation;

            recommendationBox.appendChild(item);

        });


        // Scroll result into view on small screens
        if (window.innerWidth <= 600) {

            result.scrollIntoView({
                behavior: "smooth",
                block: "nearest"
            });

        }

    });

}


// ==========================================================
// SHRIVAUTOCARE CUSTOM SERVICE DROPDOWNS
// ==========================================================

const customSelects =
    document.querySelectorAll(".custom-select");


customSelects.forEach(function (customSelect) {

    const trigger =
        customSelect.querySelector(
            ".custom-select-trigger"
        );

    const valueText =
        customSelect.querySelector(
            ".custom-select-value"
        );

    const hiddenInput =
        customSelect.querySelector(
            "input[type='hidden']"
        );

    const options =
        customSelect.querySelectorAll(
            ".custom-option"
        );


    if (!trigger || !valueText || !hiddenInput) {
        return;
    }


    // Open / close current dropdown
    trigger.addEventListener("click", function (event) {

        event.stopPropagation();

        // Close every other dropdown first
        customSelects.forEach(function (otherSelect) {

            if (otherSelect !== customSelect) {
                otherSelect.classList.remove("active");
            }

        });

        customSelect.classList.toggle("active");

    });


    // Select option
    options.forEach(function (option) {

        option.addEventListener("click", function (event) {

            event.stopPropagation();

            const selectedValue =
                option.dataset.value ?? "";

            const selectedText =
                option.textContent.trim();


            // Update hidden GET field
            hiddenInput.value = selectedValue;


            // Update visible dropdown label
            valueText.textContent = selectedText;


            // Update selected UI
            options.forEach(function (item) {
                item.classList.remove("selected");
            });

            option.classList.add("selected");


            // Close menu
            customSelect.classList.remove("active");


            // Submit service filters automatically
            const serviceFilterForm =
                document.getElementById(
                    "serviceFilterForm"
                );

            if (serviceFilterForm) {
                serviceFilterForm.submit();
            }

        });

    });

});


// Close custom dropdowns when clicking outside
document.addEventListener("click", function (event) {

    if (!event.target.closest(".custom-select")) {

        customSelects.forEach(function (customSelect) {
            customSelect.classList.remove("active");
        });

    }

});


// Close custom dropdown with Escape key
document.addEventListener("keydown", function (event) {

    if (event.key === "Escape") {

        customSelects.forEach(function (customSelect) {
            customSelect.classList.remove("active");
        });

    }

});


// ==========================================================
// TEMPORARY BOOKING BUTTON
// ==========================================================

document
    .querySelectorAll(".booking-coming-soon")
    .forEach(function (button) {

        button.addEventListener(
            "click",
            function () {

                alert(
                    "Service selection is ready. " +
                    "Online booking will be connected " +
                    "in the Booking phase."
                );

            }
        );

    });

    // ==========================================================
// COPY OFFER COUPON
// ==========================================================

document
    .querySelectorAll(".copy-coupon-btn")
    .forEach(function (button) {

        button.addEventListener(
            "click",
            async function () {

                const coupon =
                    button.dataset.coupon;

                try {

                    await navigator.clipboard.writeText(
                        coupon
                    );

                    const oldText =
                        button.textContent;

                    button.textContent =
                        "Copied ✓";

                    button.classList.add(
                        "copied"
                    );

                    setTimeout(
                        function () {

                            button.textContent =
                                oldText;

                            button.classList.remove(
                                "copied"
                            );

                        },
                        1800
                    );

                } catch (error) {

                    alert(
                        "Coupon code: " +
                        coupon
                    );

                }

            }
        );

    });

    // ==========================================================
// PHASE 15 - FINAL UI POLISH
// ==========================================================

document.addEventListener("DOMContentLoaded", function () {

    // ------------------------------------------------------
    // Navbar scroll state
    // ------------------------------------------------------

    const header =
        document.querySelector(".site-header");

    function updateHeader() {

        if (!header) {
            return;
        }

        if (window.scrollY > 20) {

            header.classList.add(
                "scrolled"
            );

        } else {

            header.classList.remove(
                "scrolled"
            );

        }

    }

    updateHeader();

    window.addEventListener(
        "scroll",
        updateHeader,
        {
            passive: true
        }
    );


    // ------------------------------------------------------
    // Page scroll progress
    // ------------------------------------------------------

    const progressBar =
        document.createElement("div");

    progressBar.className =
        "page-scroll-progress";

    document.body.appendChild(
        progressBar
    );


    function updateProgress() {

        const scrollTop =
            window.scrollY;

        const documentHeight =
            document.documentElement.scrollHeight
            -
            window.innerHeight;

        const progress =
            documentHeight > 0
                ? (scrollTop / documentHeight) * 100
                : 0;

        progressBar.style.width =
            progress + "%";

    }

    updateProgress();

    window.addEventListener(
        "scroll",
        updateProgress,
        {
            passive: true
        }
    );

});