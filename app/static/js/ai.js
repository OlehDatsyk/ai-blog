/**
 * ai.js
 *
 * Wires up the AI toolbar in the post editor to the `/api/ai/*`
 * endpoints (see app/routers/ai.py). Each action shows a modal with a
 * loading state, then the result with an "Apply" action that writes
 * back into the editor's form fields.
 */

function aiModalEls() {
    return {
        modal: document.getElementById("ai-modal"),
        title: document.getElementById("ai-modal-title"),
        body: document.getElementById("ai-modal-body"),
        closeBtn: document.getElementById("ai-modal-close"),
    };
}

function openAiModal(title) {
    const els = aiModalEls();
    els.title.textContent = title;
    els.body.innerHTML = `
        <div class="modal-loading">
            <span class="spinner" aria-hidden="true"></span>
            <span>Thinking with AI...</span>
        </div>
    `;
    els.modal.classList.remove("hidden");
}

function closeAiModal() {
    aiModalEls().modal.classList.add("hidden");
}

function setAiModalError(message) {
    const els = aiModalEls();
    els.body.innerHTML = `
        <p class="text-muted">Something went wrong:</p>
        <p><strong>${escapeHtml(message)}</strong></p>
        <p class="field-hint">
            Tip: AI features require a valid <code>OPENAI_API_KEY</code> in your
            <code>.env</code> file. See INSTRUCTION.md for setup help.
        </p>
    `;
}

function setAiModalContent(html) {
    aiModalEls().body.innerHTML = html;
}

/** Wraps an async AI action with modal loading/error handling. */
async function runAiAction(title, action) {
    openAiModal(title);
    try {
        await action();
    } catch (err) {
        setAiModalError(err.message || "Unknown error.");
    }
}

// ---------------------------------------------------------------------
// Generate Article
// ---------------------------------------------------------------------
function promptGenerateArticleForm() {
    return `
        <label class="field-label" for="ai-topic">Topic</label>
        <input type="text" id="ai-topic" class="input" placeholder="e.g. Getting started with FastAPI">
        <label class="field-label" for="ai-tone">Tone</label>
        <select id="ai-tone" class="input">
            <option value="informative">Informative</option>
            <option value="casual">Casual</option>
            <option value="professional">Professional</option>
            <option value="enthusiastic">Enthusiastic</option>
            <option value="technical">Technical</option>
        </select>
        <label class="field-label" for="ai-length">Length</label>
        <select id="ai-length" class="input">
            <option value="short">Short (~300-450 words)</option>
            <option value="medium" selected>Medium (~600-900 words)</option>
            <option value="long">Long (~1200-1600 words)</option>
        </select>
        <label class="field-label" for="ai-keywords">Keywords (comma separated, optional)</label>
        <input type="text" id="ai-keywords" class="input" placeholder="fastapi, python, api">
        <button class="btn btn-ai" id="ai-generate-article-submit">Generate</button>
    `;
}

function handleGenerateArticle() {
    openAiModal("Generate Article");
    setAiModalContent(promptGenerateArticleForm());
    document.getElementById("ai-generate-article-submit").addEventListener("click", async () => {
        const topic = document.getElementById("ai-topic").value.trim();
        if (!topic) {
            showToast("Please enter a topic.", "error");
            return;
        }
        const tone = document.getElementById("ai-tone").value;
        const length = document.getElementById("ai-length").value;
        const keywords = document
            .getElementById("ai-keywords")
            .value.split(",")
            .map((k) => k.trim())
            .filter(Boolean);

        setAiModalContent('<div class="modal-loading"><span class="spinner"></span><span>Writing your article...</span></div>');
        try {
            const result = await apiRequest("/ai/generate-article", {
                method: "POST",
                body: { topic, tone, length, keywords },
            });
            setAiModalContent(`
                <p><strong>Title:</strong> ${escapeHtml(result.title)}</p>
                <p class="text-muted">${escapeHtml(result.excerpt)}</p>
                <button class="btn btn-primary" id="ai-apply-article">Use This Article</button>
            `);
            document.getElementById("ai-apply-article").addEventListener("click", () => {
                document.getElementById("post-title").value = result.title;
                document.getElementById("post-content").value = result.content_markdown;
                document.getElementById("post-excerpt").value = result.excerpt;
                renderPreview();
                closeAiModal();
                showToast("Article applied. Review and save when ready.", "success");
            });
        } catch (err) {
            setAiModalError(err.message);
        }
    });
}

// ---------------------------------------------------------------------
// Improve Writing
// ---------------------------------------------------------------------
function handleImproveWriting() {
    const content = document.getElementById("post-content").value.trim();
    if (!content) {
        showToast("Write some content first.", "error");
        return;
    }
    runAiAction("Improve Writing", async () => {
        const result = await apiRequest("/ai/improve-writing", {
            method: "POST",
            body: { content_markdown: content },
        });
        setAiModalContent(`
            <p class="text-muted">Preview of the improved content:</p>
            <div class="markdown-preview" style="max-height:300px;">${window.marked.parse(result.content_markdown)}</div>
            <button class="btn btn-primary" id="ai-apply-improve">Replace Content</button>
        `);
        document.getElementById("ai-apply-improve").addEventListener("click", () => {
            document.getElementById("post-content").value = result.content_markdown;
            renderPreview();
            closeAiModal();
            showToast("Content improved.", "success");
        });
    });
}

// ---------------------------------------------------------------------
// Grammar Correction
// ---------------------------------------------------------------------
function handleGrammarCorrection() {
    const content = document.getElementById("post-content").value.trim();
    if (!content) {
        showToast("Write some content first.", "error");
        return;
    }
    runAiAction("Fix Grammar", async () => {
        const result = await apiRequest("/ai/grammar-correction", {
            method: "POST",
            body: { content_markdown: content },
        });
        setAiModalContent(`
            <p class="text-muted">${escapeHtml(result.corrections_summary)}</p>
            <div class="markdown-preview" style="max-height:300px;">${window.marked.parse(result.content_markdown)}</div>
            <button class="btn btn-primary" id="ai-apply-grammar">Replace Content</button>
        `);
        document.getElementById("ai-apply-grammar").addEventListener("click", () => {
            document.getElementById("post-content").value = result.content_markdown;
            renderPreview();
            closeAiModal();
            showToast("Grammar corrected.", "success");
        });
    });
}

// ---------------------------------------------------------------------
// SEO Optimize
// ---------------------------------------------------------------------
function handleSeoOptimize() {
    const title = document.getElementById("post-title").value.trim();
    const content = document.getElementById("post-content").value.trim();
    if (!title || !content) {
        showToast("Add a title and some content first.", "error");
        return;
    }
    runAiAction("SEO Optimize", async () => {
        const result = await apiRequest("/ai/seo-optimize", {
            method: "POST",
            body: { title, content_markdown: content },
        });
        setAiModalContent(`
            <p><strong>SEO Title:</strong> ${escapeHtml(result.seo_title)}</p>
            <p><strong>SEO Description:</strong> ${escapeHtml(result.seo_description)}</p>
            <p><strong>Keywords:</strong> ${result.suggested_keywords.map(escapeHtml).join(", ")}</p>
            <button class="btn btn-primary" id="ai-apply-seo">Apply SEO Fields</button>
        `);
        document.getElementById("ai-apply-seo").addEventListener("click", () => {
            document.getElementById("post-seo-title").value = result.seo_title;
            document.getElementById("post-seo-description").value = result.seo_description;
            const kwContainer = document.getElementById("seo-keywords");
            kwContainer.innerHTML = result.suggested_keywords
                .map((k) => `<span class="tag-pill">#${escapeHtml(k)}</span>`)
                .join("");
            closeAiModal();
            showToast("SEO fields applied.", "success");
        });
    });
}

// ---------------------------------------------------------------------
// Generate Titles
// ---------------------------------------------------------------------
function handleGenerateTitles() {
    const content = document.getElementById("post-content").value.trim();
    if (!content) {
        showToast("Write some content first.", "error");
        return;
    }
    runAiAction("Generate Titles", async () => {
        const result = await apiRequest("/ai/generate-titles", {
            method: "POST",
            body: { content_markdown: content, count: 5 },
        });
        setAiModalContent(
            '<p class="text-muted">Click a title to use it:</p>' +
                '<div style="display:flex; flex-direction:column; gap:0.5rem;">' +
                result.titles
                    .map(
                        (t, i) =>
                            `<button class="btn btn-ghost ai-title-option" data-index="${i}" style="text-align:left;">${escapeHtml(t)}</button>`
                    )
                    .join("") +
                "</div>"
        );
        document.querySelectorAll(".ai-title-option").forEach((btn) => {
            btn.addEventListener("click", () => {
                document.getElementById("post-title").value = result.titles[Number(btn.dataset.index)];
                closeAiModal();
                showToast("Title applied.", "success");
            });
        });
    });
}

// ---------------------------------------------------------------------
// Generate Summary
// ---------------------------------------------------------------------
function handleGenerateSummary() {
    const content = document.getElementById("post-content").value.trim();
    if (!content) {
        showToast("Write some content first.", "error");
        return;
    }
    runAiAction("Generate Summary", async () => {
        const result = await apiRequest("/ai/generate-summary", {
            method: "POST",
            body: { content_markdown: content, max_words: 60 },
        });
        setAiModalContent(`
            <p>${escapeHtml(result.summary)}</p>
            <button class="btn btn-primary" id="ai-apply-summary">Use as Excerpt</button>
        `);
        document.getElementById("ai-apply-summary").addEventListener("click", () => {
            document.getElementById("post-excerpt").value = result.summary;
            closeAiModal();
            showToast("Excerpt applied.", "success");
        });
    });
}

// ---------------------------------------------------------------------
// Generate Tags
// ---------------------------------------------------------------------
function handleGenerateTags() {
    const content = document.getElementById("post-content").value.trim();
    if (!content) {
        showToast("Write some content first.", "error");
        return;
    }
    runAiAction("Generate Tags", async () => {
        const result = await apiRequest("/ai/generate-tags", {
            method: "POST",
            body: { content_markdown: content, max_tags: 6 },
        });
        setAiModalContent(`
            <p class="text-muted">Suggested tags:</p>
            <p>${result.tags.map((t) => `<span class="tag-pill">#${escapeHtml(t)}</span>`).join(" ")}</p>
            <button class="btn btn-primary" id="ai-apply-tags">Apply Tags</button>
        `);
        document.getElementById("ai-apply-tags").addEventListener("click", () => {
            const tagsInput = document.getElementById("post-tags");
            const existing = tagsInput.value
                .split(",")
                .map((t) => t.trim())
                .filter(Boolean);
            const merged = Array.from(new Set([...existing, ...result.tags]));
            tagsInput.value = merged.join(", ");
            closeAiModal();
            showToast("Tags applied.", "success");
        });
    });
}

document.addEventListener("DOMContentLoaded", function () {
    if (!document.querySelector(".editor-page")) return;

    document.getElementById("ai-generate-article-btn").addEventListener("click", handleGenerateArticle);
    document.getElementById("ai-improve-writing-btn").addEventListener("click", handleImproveWriting);
    document.getElementById("ai-grammar-btn").addEventListener("click", handleGrammarCorrection);
    document.getElementById("ai-seo-btn").addEventListener("click", handleSeoOptimize);
    document.getElementById("ai-titles-btn").addEventListener("click", handleGenerateTitles);
    document.getElementById("ai-summary-btn").addEventListener("click", handleGenerateSummary);
    document.getElementById("ai-tags-btn").addEventListener("click", handleGenerateTags);

    document.getElementById("ai-modal-close").addEventListener("click", closeAiModal);
    document.getElementById("ai-modal").addEventListener("click", (e) => {
        if (e.target.id === "ai-modal") closeAiModal();
    });
});
