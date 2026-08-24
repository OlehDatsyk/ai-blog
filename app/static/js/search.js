/**
 * search.js
 *
 * Powers the search page (app/templates/search.html): calls the posts
 * API with a `q` query parameter and renders matching published posts
 * as cards, reusing the same markup style as the homepage.
 */

function renderSearchCard(post) {
    const categoryHtml = post.category
        ? `<a href="/?category=${post.category.slug}" class="post-card-category">${escapeHtml(post.category.name)}</a>`
        : "";
    const tagsHtml = (post.tags || [])
        .map((t) => `<a href="/?tag=${t.slug}" class="tag-pill">#${escapeHtml(t.name)}</a>`)
        .join("");

    return `
        <article class="post-card">
            <div class="post-card-body">
                ${categoryHtml}
                <h2 class="post-card-title"><a href="/post/${post.slug}">${escapeHtml(post.title)}</a></h2>
                <p class="post-card-excerpt">${escapeHtml(post.excerpt || "")}</p>
                <div class="post-card-meta">
                    <time>${formatDate(post.created_at)}</time>
                    <span class="post-card-tags">${tagsHtml}</span>
                </div>
            </div>
        </article>
    `;
}

async function runSearch(query) {
    const resultsContainer = document.getElementById("search-results");
    const status = document.getElementById("search-status");

    if (!query) {
        resultsContainer.innerHTML = "";
        status.textContent = "Enter a search term above to find posts.";
        return;
    }

    status.textContent = "Searching...";
    resultsContainer.innerHTML = "";

    try {
        const data = await apiRequest(`/posts?q=${encodeURIComponent(query)}&published_only=true&per_page=50`);
        if (!data.items.length) {
            status.textContent = `No posts found for "${query}".`;
            return;
        }
        status.textContent = `Found ${data.total} post${data.total === 1 ? "" : "s"} for "${query}".`;
        resultsContainer.innerHTML = data.items.map(renderSearchCard).join("");
    } catch (err) {
        status.textContent = `Search failed: ${err.message}`;
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const resultsContainer = document.getElementById("search-results");
    if (!resultsContainer) return;

    const initialQuery = resultsContainer.dataset.query || "";
    runSearch(initialQuery);

    const form = document.querySelector(".search-form");
    form.addEventListener("submit", (e) => {
        e.preventDefault();
        const query = document.getElementById("search-input").value.trim();
        const url = new URL(window.location.href);
        url.searchParams.set("q", query);
        window.history.pushState({}, "", url);
        resultsContainer.dataset.query = query;
        runSearch(query);
    });
});
