// =========================================================
// AI RESUME FEEDBACK SYSTEM
// Main JavaScript
// =========================================================

document.addEventListener("DOMContentLoaded", function () {

    // =====================================================
    // NAVBAR SCROLL EFFECT
    // =====================================================

    const navbar = document.querySelector(".navbar");

    if (navbar) {

        function handleNavbarScroll() {

            if (window.scrollY > 30) {
                navbar.classList.add("scrolled");
            } else {
                navbar.classList.remove("scrolled");
            }

        }

        window.addEventListener("scroll", handleNavbarScroll);

        handleNavbarScroll();
    }


    // =====================================================
    // SMOOTH SCROLL
    // =====================================================

    const links = document.querySelectorAll('a[href^="#"]');

    links.forEach(function (link) {

        link.addEventListener("click", function (event) {

            const targetId = this.getAttribute("href");

            if (!targetId || targetId === "#") {
                return;
            }

            const target = document.querySelector(targetId);

            if (target) {

                event.preventDefault();

                target.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });

            }

        });

    });


    // =====================================================
    // FADE-IN ANIMATION
    // =====================================================

    const animatedElements = document.querySelectorAll(
        ".feature-card, .step, .resume-card"
    );

    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver(
            function (entries) {

                entries.forEach(function (entry) {

                    if (entry.isIntersecting) {

                        entry.target.classList.add(
                            "show-animation"
                        );

                        observer.unobserve(entry.target);

                    }

                });

            },
            {
                threshold: 0.15
            }
        );

        animatedElements.forEach(function (element) {

            element.classList.add(
                "before-animation"
            );

            observer.observe(element);

        });

    }


    // =====================================================
    // BUTTON CLICK EFFECT
    // =====================================================

    const buttons = document.querySelectorAll(
        ".primary-btn, .secondary-btn, .analyze-btn, .browse-btn"
    );

    buttons.forEach(function (button) {

        button.addEventListener("click", function () {

            this.classList.add("button-clicked");

            setTimeout(() => {

                this.classList.remove(
                    "button-clicked"
                );

            }, 200);

        });

    });


    // =====================================================
    // SCORE COUNTER
    // =====================================================

    const scoreElements = document.querySelectorAll(
        "#resumeScore, .score-circle span"
    );

    scoreElements.forEach(function (scoreElement) {

        let scoreText =
            scoreElement.textContent.trim();

        /*
         * Extract only the number.
         * Example:
         * "85"       -> 85
         * "85%"      -> 85
         * "85 / 100" -> 85
         */

        const match =
            scoreText.match(/\d+/);

        if (!match) {
            return;
        }

        const finalScore =
            parseInt(match[0], 10);

        if (
            isNaN(finalScore) ||
            finalScore < 0
        ) {
            return;
        }

        /*
         * Avoid animation for extremely large values.
         */

        if (finalScore > 1000) {
            return;
        }

        let currentScore = 0;

        scoreElement.textContent = "0";

        const duration = 900;

        const steps = Math.max(
            finalScore,
            1
        );

        const intervalTime =
            duration / steps;

        const interval =
            setInterval(function () {

                currentScore++;

                scoreElement.textContent =
                    currentScore;

                if (
                    currentScore >=
                    finalScore
                ) {

                    clearInterval(interval);

                    scoreElement.textContent =
                        finalScore;

                }

            }, intervalTime);

    });


    // =====================================================
    // PROGRESS BAR ANIMATION
    // =====================================================

    const progressBars =
        document.querySelectorAll(
            ".progress div"
        );

    progressBars.forEach(function (bar) {

        /*
         * Read width from inline style.
         *
         * Example:
         * style="width: 85%"
         */

        const originalWidth =
            bar.style.width;

        if (!originalWidth) {
            return;
        }

        bar.style.width = "0%";

        setTimeout(function () {

            bar.style.width =
                originalWidth;

        }, 300);

    });


    // =====================================================
    // FILE UPLOAD SYSTEM
    // =====================================================

    const fileInput =
        document.querySelector(
            'input[type="file"]'
        );

    const dropZone =
        document.querySelector(
            ".drop-zone"
        );

    const browseButton =
        document.querySelector(
            ".browse-btn"
        );

    const selectedFileBox =
        document.querySelector(
            ".selected-file"
        );

    const selectedFileName =
        document.querySelector(
            ".selected-file-info strong"
        );

    const selectedFileSize =
        document.querySelector(
            ".selected-file-info span"
        );

    const removeFileButton =
        document.querySelector(
            ".remove-file"
        );

    const analyzeButton =
        document.querySelector(
            ".analyze-btn"
        );


    // =====================================================
    // ALLOWED FILE TYPES
    // =====================================================

    const allowedExtensions = [
        "pdf",
        "doc",
        "docx"
    ];


    // =====================================================
    // FORMAT FILE SIZE
    // =====================================================

    function formatFileSize(bytes) {

        if (!bytes || bytes === 0) {
            return "0 KB";
        }

        const units = [
            "Bytes",
            "KB",
            "MB",
            "GB"
        ];

        const index =
            Math.floor(
                Math.log(bytes) /
                Math.log(1024)
            );

        const size =
            bytes /
            Math.pow(1024, index);

        return (
            size.toFixed(
                index === 0 ? 0 : 1
            ) +
            " " +
            units[index]
        );

    }


    // =====================================================
    // CHECK FILE
    // =====================================================

    function isValidFile(file) {

        if (!file) {
            return false;
        }

        const fileName =
            file.name.toLowerCase();

        const extension =
            fileName
                .split(".")
                .pop();

        return allowedExtensions.includes(
            extension
        );

    }


    // =====================================================
    // SHOW SELECTED FILE
    // =====================================================

    function showSelectedFile(file) {

        if (!file) {
            return;
        }

        if (!isValidFile(file)) {

            alert(
                "Invalid file type.\n\nPlease upload a PDF, DOC, or DOCX resume."
            );

            clearSelectedFile();

            return;
        }


        // File name

        if (selectedFileName) {

            selectedFileName.textContent =
                file.name;

        }


        // File size

        if (selectedFileSize) {

            selectedFileSize.textContent =
                formatFileSize(file.size);

        }


        // Show selected file box

        if (selectedFileBox) {

            selectedFileBox.style.display =
                "flex";

        }


        // Enable analyze button

        if (analyzeButton) {

            analyzeButton.disabled =
                false;

        }

    }


    // =====================================================
    // CLEAR SELECTED FILE
    // =====================================================

    function clearSelectedFile() {

        if (fileInput) {

            fileInput.value = "";

        }


        if (selectedFileBox) {

            selectedFileBox.style.display =
                "none";

        }


        if (selectedFileName) {

            selectedFileName.textContent =
                "";

        }


        if (selectedFileSize) {

            selectedFileSize.textContent =
                "";

        }


        if (analyzeButton) {

            analyzeButton.disabled =
                true;

        }

    }


    // =====================================================
    // FILE INPUT CHANGE
    // =====================================================

    if (fileInput) {

        fileInput.addEventListener(
            "change",
            function () {

                if (
                    this.files &&
                    this.files.length > 0
                ) {

                    showSelectedFile(
                        this.files[0]
                    );

                } else {

                    clearSelectedFile();

                }

            }
        );

    }


    // =====================================================
    // BROWSE BUTTON
    // =====================================================

    if (browseButton && fileInput) {

        browseButton.addEventListener(
            "click",
            function (event) {

                event.preventDefault();

                fileInput.click();

            }
        );

    }


    // =====================================================
    // DROP ZONE CLICK
    // =====================================================

    if (dropZone && fileInput) {

        dropZone.addEventListener(
            "click",
            function (event) {

                /*
                 * Don't trigger file picker when
                 * clicking the Browse button.
                 */

                if (
                    event.target.closest(
                        ".browse-btn"
                    )
                ) {
                    return;
                }

                fileInput.click();

            }
        );

    }


    // =====================================================
    // DRAG OVER
    // =====================================================

    if (dropZone) {

        dropZone.addEventListener(
            "dragover",
            function (event) {

                event.preventDefault();

                dropZone.classList.add(
                    "drag-active"
                );

            }
        );


        // =================================================
        // DRAG ENTER
        // =================================================

        dropZone.addEventListener(
            "dragenter",
            function (event) {

                event.preventDefault();

                dropZone.classList.add(
                    "drag-active"
                );

            }
        );


        // =================================================
        // DRAG LEAVE
        // =================================================

        dropZone.addEventListener(
            "dragleave",
            function (event) {

                event.preventDefault();

                /*
                 * Remove active state only when
                 * actually leaving drop zone.
                 */

                if (
                    !dropZone.contains(
                        event.relatedTarget
                    )
                ) {

                    dropZone.classList.remove(
                        "drag-active"
                    );

                }

            }
        );


        // =================================================
        // DROP
        // =================================================

        dropZone.addEventListener(
            "drop",
            function (event) {

                event.preventDefault();

                dropZone.classList.remove(
                    "drag-active"
                );

                const files =
                    event.dataTransfer.files;

                if (
                    files &&
                    files.length > 0
                ) {

                    const file =
                        files[0];

                    if (fileInput) {

                        /*
                         * Put dropped file into
                         * file input so Flask receives it.
                         */

                        try {

                            const dataTransfer =
                                new DataTransfer();

                            dataTransfer.items.add(
                                file
                            );

                            fileInput.files =
                                dataTransfer.files;

                        } catch (error) {

                            console.warn(
                                "Could not assign dropped file to input.",
                                error
                            );

                        }

                    }

                    showSelectedFile(file);

                }

            }
        );

    }


    // =====================================================
    // REMOVE SELECTED FILE
    // =====================================================

    if (removeFileButton) {

        removeFileButton.addEventListener(
            "click",
            function (event) {

                event.preventDefault();

                event.stopPropagation();

                clearSelectedFile();

            }
        );

    }


    // =====================================================
    // INITIAL FILE STATE
    // =====================================================

    if (fileInput) {

        if (
            fileInput.files &&
            fileInput.files.length > 0
        ) {

            showSelectedFile(
                fileInput.files[0]
            );

        } else {

            /*
             * If no file is selected,
             * keep analyze button disabled.
             */

            if (analyzeButton) {

                analyzeButton.disabled =
                    true;

            }

            if (selectedFileBox) {

                selectedFileBox.style.display =
                    "none";

            }

        }

    }


    // =====================================================
    // ANALYZE BUTTON
    // =====================================================

    if (analyzeButton) {

        analyzeButton.addEventListener(
            "click",
            function (event) {

                /*
                 * If the button is inside a form,
                 * allow normal form submission.
                 */

                if (!fileInput) {
                    return;
                }


                if (
                    !fileInput.files ||
                    fileInput.files.length === 0
                ) {

                    event.preventDefault();

                    alert(
                        "Please select a resume before analyzing."
                    );

                    return;

                }


                const file =
                    fileInput.files[0];

                if (!isValidFile(file)) {

                    event.preventDefault();

                    alert(
                        "Please upload a PDF, DOC, or DOCX resume."
                    );

                    return;

                }


                /*
                 * Prevent double submission.
                 */

                if (
                    analyzeButton.dataset.submitting ===
                    "true"
                ) {

                    event.preventDefault();

                    return;

                }


                analyzeButton.dataset.submitting =
                    "true";


                /*
                 * Show loading state.
                 */

                analyzeButton.disabled =
                    true;

                analyzeButton.innerHTML =
                    `
                    <span class="loading-spinner"></span>
                    Analyzing Resume...
                    `;

            }
        );

    }


    // =====================================================
    // PASSWORD SHOW / HIDE
    // =====================================================

    const passwordToggles =
        document.querySelectorAll(
            ".password-toggle"
        );

    passwordToggles.forEach(function (toggle) {

        toggle.addEventListener(
            "click",
            function () {

                let input = null;


                /*
                 * First try parent element.
                 */

                if (this.parentElement) {

                    input =
                        this.parentElement.querySelector(
                            "input"
                        );

                }


                /*
                 * If not found, search nearby container.
                 */

                if (!input) {

                    const container =
                        this.closest(
                            ".password-field, .input-group, .form-group"
                        );

                    if (container) {

                        input =
                            container.querySelector(
                                "input"
                            );

                    }

                }


                if (!input) {
                    return;
                }


                if (
                    input.type === "password"
                ) {

                    input.type = "text";

                    this.textContent =
                        "🙈";

                    this.setAttribute(
                        "aria-label",
                        "Hide password"
                    );

                } else {

                    input.type = "password";

                    this.textContent =
                        "👁";

                    this.setAttribute(
                        "aria-label",
                        "Show password"
                    );

                }

            }
        );

    });


    // =====================================================
    // AUTO HIDE FLASH MESSAGES
    // =====================================================

    const alerts =
        document.querySelectorAll(
            ".alert"
        );

    alerts.forEach(function (alert) {

        /*
         * Give success/error messages
         * a small transition.
         */

        alert.style.transition =
            "opacity 0.4s ease, transform 0.4s ease";


        setTimeout(function () {

            alert.style.opacity =
                "0";

            alert.style.transform =
                "translateY(-10px)";


            setTimeout(function () {

                if (
                    alert &&
                    alert.parentNode
                ) {

                    alert.remove();

                }

            }, 400);

        }, 4000);

    });


    // =====================================================
    // MOBILE SIDEBAR ACTIVE LINK
    // =====================================================

    const sidebarLinks =
        document.querySelectorAll(
            ".sidebar-link"
        );

    sidebarLinks.forEach(function (link) {

        link.addEventListener(
            "click",
            function () {

                sidebarLinks.forEach(
                    function (item) {

                        item.classList.remove(
                            "active"
                        );

                    }
                );

                this.classList.add(
                    "active"
                );

            }
        );

    });


    // =====================================================
    // RESULT PAGE - SCORE MESSAGE
    // =====================================================

    const resultScore =
        document.querySelector(
            "#resumeScore"
        );

    const scoreMessage =
        document.querySelector(
            ".score-message h2"
        );

    if (
        resultScore &&
        scoreMessage
    ) {

        const score =
            parseInt(
                resultScore.textContent
            );

        if (!isNaN(score)) {

            if (score >= 85) {

                scoreMessage.textContent =
                    "Excellent Resume!";

            } else if (score >= 70) {

                scoreMessage.textContent =
                    "Strong Resume!";

            } else if (score >= 50) {

                scoreMessage.textContent =
                    "Good Start!";

            } else {

                scoreMessage.textContent =
                    "Needs Improvement";

            }

        }

    }


    // =====================================================
    // RESULT PAGE - PROGRESS WIDTH
    // =====================================================

    const matchProgress =
        document.querySelector(
            ".match-score .progress div"
        );

    const matchPercentage =
        document.querySelector(
            ".match-header strong"
        );

    if (
        matchProgress &&
        matchPercentage
    ) {

        const percentage =
            parseInt(
                matchPercentage.textContent
            );

        if (
            !isNaN(percentage) &&
            percentage >= 0
        ) {

            matchProgress.style.width =
                "0%";

            setTimeout(function () {

                matchProgress.style.width =
                    Math.min(
                        percentage,
                        100
                    ) + "%";

            }, 400);

        }

    }


    // =====================================================
    // HISTORY CARD HOVER
    // =====================================================

    const historyCards =
        document.querySelectorAll(
            ".history-card"
        );

    historyCards.forEach(function (card) {

        card.addEventListener(
            "mouseenter",
            function () {

                this.classList.add(
                    "history-hover"
                );

            }
        );

        card.addEventListener(
            "mouseleave",
            function () {

                this.classList.remove(
                    "history-hover"
                );

            }
        );

    });


    // =====================================================
    // CONFIRM LOGOUT
    // =====================================================

    const logoutLinks =
        document.querySelectorAll(
            ".logout-link"
        );

    logoutLinks.forEach(function (logout) {

        logout.addEventListener(
            "click",
            function (event) {

                const confirmed =
                    confirm(
                        "Are you sure you want to logout?"
                    );

                if (!confirmed) {

                    event.preventDefault();

                }

            }
        );

    });


    // =====================================================
    // PREVENT MULTIPLE FORM SUBMISSIONS
    // =====================================================

    const forms =
        document.querySelectorAll(
            "form"
        );

    forms.forEach(function (form) {

        /*
         * Don't interfere with upload form
         * because analyze button already handles it.
         */

        if (
            form.querySelector(
                ".analyze-btn"
            )
        ) {
            return;
        }


        form.addEventListener(
            "submit",
            function () {

                const submitButtons =
                    form.querySelectorAll(
                        'button[type="submit"], input[type="submit"]'
                    );

                submitButtons.forEach(
                    function (button) {

                        if (
                            button.dataset.submitted ===
                            "true"
                        ) {
                            return;
                        }

                        button.dataset.submitted =
                            "true";

                        /*
                         * Small loading indication
                         * without changing button text
                         * too aggressively.
                         */

                        button.style.opacity =
                            "0.75";

                    }
                );

            }
        );

    });


    // =====================================================
    // CONSOLE MESSAGE
    // =====================================================

    console.log(
        "ResumeAI JavaScript loaded successfully."
    );

});