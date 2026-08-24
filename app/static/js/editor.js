/**
 * editor.js
 *
 * Powers the post editor page (app/templates/editor.html):
 *   - Loads an existing post (if editing) or starts blank (if creating).
 *   - Live Markdown preview using marked.js.
 *   - Loads categories into the <select>, allows creating new ones inline.
 *   - Saves (create or update) via the JSON API.
 *   - Publish toggle and delete button.
 *
 * AI-assisted actions (Generate Article, Improve Writing, etc.) live in
 * ai.js and operate on the same DOM elements defined here.
 */

const editorState = {
    postId: null,
    categories: [],
};

function editorEls() {
    return {
        page: document.querySelector(".editor-page"),
        title: document.getElementById("post-title"),
        content: document.getElementById("post-content"),
        preview: document.getElementById("markdown-preview"),
        category: document.getElementById("post-category"),
        tags: document.getElementById("post-tags"),
        excerpt: document.getElementById("post-excerpt"),
        coverImage: document.getElementById("post-cover-image"),
        seoTitle: document.getElementById("post-seo-title"),
        seoDescription: document.getElementById("post-seo-description"),
        seoKeywords: document.getElementById("seo-keywords"),
        publishToggle: document.getElementById("editor-publish-toggle"),
        saveBtn: document.getElementById("editor-save-btn"),
        deleteBtn: document.getElementById("editor-delete-btn"),
        saveStatus: document.getElementById("editor-save-status"),
        split: document.getElementById("editor-split"),
    };
}

function renderPreview() {
    const els = editorEls();
    if (!els.content || !els.preview) return;
    const raw = els.content.value || "";
    els.preview.innerHTML = window.marked ? window.marked.parse(raw) : escapeHtml(raw);
}

async function loadCategories(selectedId) {
    const els = editorEls();
    try {
        const categories = await apiRequest("/categories");
        editorState.categories = categories;
        els.category.innerHTML =
            '<option value="">No category</option>' +
            categories
                .map(
                    (c) =>
                        `<option value="${c.id}" ${String(c.id) === String(selectedId) ? "selected" : ""}>${escapeHtml(c.name)}</option>`
                )
                .join("") +
            '<option value="__new__">+ Create new category...</option>';
    } catch (err) {
        showToast(`Could not load categories: ${err.message}`, "error");
    }
}

async function handleCategoryChange() {
    const els = editorEls();
    if (els.category.value !== "__new__") return;
    const name = window.prompt("New category name:");
    if (!name || !name.trim()) {
        els.category.value = "";
        return;
    }
    try {
        const category = await apiRequest("/categories", { method: "POST", body: { name: name.trim() } });
        await loadCategories(category.id);
    } catch (err) {
        showToast(`Could not create category: ${err.message}`, "error");
        els.category.value = "";
    }
}

function populateForm(post) {
    const els = editorEls();
    els.title.value = post.title || "";
    els.content.value = post.content_markdown || "";
    els.excerpt.value = post.excerpt || "";
    els.coverImage.value = post.cover_image_url || "";
    els.seoTitle.value = post.seo_title || "";
    els.seoDescription.value = post.seo_description || "";
    els.tags.value = (post.tags || []).map((t) => t.name).join(", ");
    els.publishToggle.checked = !!post.is_published;
    renderPreview();
}

async function loadPost(postId) {
    try {
        const post = await apiRequest(`/posts/${postId}`);
        populateForm(post);
        await loadCategories(post.category ? post.category.id : "");
    } catch (err) {
        showToast(`Could not load post: ${err.message}`, "error");
    }
}

function collectFormData() {
    const els = editorEls();
    const tagNames = els.tags.value
        .split(",")
        .map((t) => t.trim())
        .filter(Boolean);

    return {
        title: els.title.value.trim(),
        content_markdown: els.content.value,
        excerpt: els.excerpt.value.trim() || null,
        cover_image_url: els.coverImage.value.trim() || null,
        seo_title: els.seoTitle.value.trim() || null,
        seo_description: els.seoDescription.value.trim() || null,
        category_id: els.category.value && els.category.value !== "__new__" ? Number(els.category.value) : null,
        tag_names: tagNames,
        is_published: els.publishToggle.checked,
    };
}

async function savePost() {
    const els = editorEls();
    const data = collectFormData();

    if (!data.title) {
        showToast("Please enter a title before saving.", "error");
        els.title.focus();
        return;
    }

    els.saveBtn.disabled = true;
    els.saveStatus.textContent = "Saving...";

    try {
        let post;
        if (editorState.postId) {
            post = await apiRequest(`/posts/${editorState.postId}`, { method: "PATCH", body: data });
        } else {
            post = await apiRequest("/posts", { method: "POST", body: data });
            editorState.postId = post.id;
            window.history.replaceState({}, "", `/editor/${post.id}`);
            const deleteBtn = document.getElementById("editor-delete-btn");
            if (!deleteBtn) {
                els.saveBtn.insertAdjacentHTML(
                    "afterend",
                    '<button id="editor-delete-btn" class="btn btn-danger">Delete</button>'
                );
                document.getElementById("editor-delete-btn").addEventListener("click", deletePost);
            }
        }
        els.saveStatus.textContent = `Saved at ${new Date().toLocaleTimeString()}`;
        showToast("Post saved.", "success");
    } catch (err) {
        showToast(`Could not save post: ${err.message}`, "error");
        els.saveStatus.textContent = "Save failed.";
    } finally {
        els.saveBtn.disabled = false;
    }
}

async function deletePost() {
    if (!editorState.postId) return;
    const confirmed = window.confirm("Delete this post permanently? This cannot be undone.");
    if (!confirmed) return;

    try {
        await apiRequest(`/posts/${editorState.postId}`, { method: "DELETE" });
        showToast("Post deleted.", "success");
        window.location.href = "/dashboard";
    } catch (err) {
        showToast(`Could not delete post: ${err.message}`, "error");
    }
}

function setupViewToggle() {
    const buttons = document.querySelectorAll(".view-toggle-btn");
    const split = document.getElementById("editor-split");
    buttons.forEach((btn) => {
        btn.addEventListener("click", () => {
            buttons.forEach((b) => b.classList.remove("active"));
            btn.classList.add("active");
            split.setAttribute("data-view", btn.dataset.view);
            if (btn.dataset.view !== "write") renderPreview();
        });
    });
}

function setupAutosizeAndPreview() {
    const els = editorEls();
    let debounceTimer;
    els.content.addEventListener("input", () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(renderPreview, 150);
    });
}

document.addEventListener("DOMContentLoaded", function () {
    const page = document.querySelector(".editor-page");
    if (!page) return;

    const postId = page.dataset.postId;
    editorState.postId = postId ? Number(postId) : null;

    setupViewToggle();
    setupAutosizeAndPreview();

    document.getElementById("post-category").addEventListener("change", handleCategoryChange);
    document.getElementById("editor-save-btn").addEventListener("click", savePost);
    const deleteBtn = document.getElementById("editor-delete-btn");
    if (deleteBtn) deleteBtn.addEventListener("click", deletePost);

    if (editorState.postId) {
        loadPost(editorState.postId);
    } else {
        loadCategories("");
    }
});
