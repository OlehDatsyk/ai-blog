/**
 * theme.js
 *
 * Handles dark mode toggling and persistence. Runs before the rest of
 * main.js so the correct theme is applied as early as possible
 * (avoids a flash of the wrong theme).
 */
(function () {
    "use strict";

    const STORAGE_KEY = "ai-blog-theme";
    const root = document.documentElement;

    function getPreferredTheme() {
        const stored = localStorage.getItem(STORAGE_KEY);
        if (stored === "light" || stored === "dark") return stored;
        return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    }

    function applyTheme(theme) {
        root.setAttribute("data-theme", theme);
        localStorage.setItem(STORAGE_KEY, theme);
    }

    // Apply immediately on load.
    applyTheme(getPreferredTheme());

    document.addEventListener("DOMContentLoaded", function () {
        const toggle = document.getElementById("theme-toggle");
        if (!toggle) return;
        toggle.addEventListener("click", function () {
            const current = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
            applyTheme(current === "dark" ? "light" : "dark");
        });
    });
})();
