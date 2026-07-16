/**
 * main.js
 *
 * Shared utilities used across every page: a small fetch-based API
 * client, a toast notification helper, and the mobile navbar toggle.
 * Loaded on every page via base.html.
 */

/** Base path for the JSON API. */
const API_BASE = "/api";

/**
 * Perform a JSON request against the API and return the parsed body.
 * Throws an Error with a human-readable message on failure.
 *
 * @param {string} path - API path, e.g. "/posts" (relative to API_BASE).
 * @param {object} [options] - fetch options; `body` may be a plain object.
 */
async function apiRequest(path, options = {}) {
    const { body, headers, ...rest } = options;
    const finalHeaders = { ...(headers || {}) };
    let finalBody = body;

    if (body && typeof body === "object") {
        finalHeaders["Content-Type"] = "application/json";
        finalBody = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(`${API_BASE}${path}`, {
            ...rest,
            headers: finalHeaders,
            body: finalBody,
        });
    } catch (networkErr) {
        throw new Error("Network error. Please check your connection and try again.");
    }

    if (response.status === 204) return null;

    let data = null;
    const text = await response.text();
    if (text) {
        try {
            data = JSON.parse(text);
        } catch (parseErr) {
            data = null;
        }
    }

    if (!response.ok) {
        const detail = data && data.detail ? data.detail : `Request failed (${response.status})`;
        const message = typeof detail === "string" ? detail : JSON.stringify(detail);
        throw new Error(message);
    }

    return data;
}

/** Show a transient toast notification. type: "info" | "success" | "error" */
function showToast(message, type = "info") {
    const container = document.getElementById("toast-container");
    if (!container) return;

    const toast = document.createElement("div");
    toast.className = `toast${type === "error" ? " toast-error" : ""}${type === "success" ? " toast-success" : ""}`;
    toast.textContent = message;
    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 4200);
}

/** Escape HTML special characters to prevent injection when building strings. */
function escapeHtml(value) {
    const div = document.createElement("div");
    div.textContent = value ?? "";
    return div.innerHTML;
}

/** Format an ISO date string as "Month D, YYYY". */
function formatDate(isoString) {
    try {
        const date = new Date(isoString);
        return date.toLocaleDateString(undefined, { year: "numeric", month: "long", day: "numeric" });
    } catch {
        return isoString;
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const toggle = document.getElementById("navbar-toggle");
    const links = document.getElementById("navbar-links");
    if (toggle && links) {
        toggle.addEventListener("click", function () {
            const isOpen = links.classList.toggle("open");
            toggle.setAttribute("aria-expanded", String(isOpen));
        });
    }
});
