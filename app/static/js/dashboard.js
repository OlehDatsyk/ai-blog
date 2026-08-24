/**
 * dashboard.js
 *
 * Powers the author dashboard (app/templates/dashboard.html):
 *   - Fetches all posts (published + drafts) with pagination.
 *   - Client-side search box and status filter.
 *   - Renders a table with quick actions: edit, view, publish/unpublish, delete.
 */

const dashboardState = {
    page: 1,
    perPage: 10,
    search: "",
    status: "all",
};

function renderStats(total, published) {
    const container = document.getElementById("dashboard-stats");
    const drafts = total - published;
    container.innerHTML = `
        <div class="stat-card"><div class="stat-value">${total}</div><div class="stat-label">Total Posts</div></div>
        <div class="stat-card"><div class="stat-value">${published}</div><div class="stat-label">Published</div></div>
        <div class="stat-card"><div class="stat-value">${drafts}</div><div class="stat-label">Drafts</div></div>
    `;
}

function renderTableRows(posts) {
    const tbody = document.getElementById("posts-table-body");
    if (!posts.length) {
        tbody.innerHTML = '<tr><td colspan="5" class="table-loading">No posts match your filters.</td></tr>';
        return;
    }

    tbody.innerHTML = posts
        .map((post) => {
            const statusClass = post.is_published ? "status-published" : "status-draft";
            const statusText = post.is_published ? "Published" : "Draft";
            const categoryName = post.category ? escapeHtml(post.category.name) : "-";
            return `
                <tr>
                    <td><a href="/editor/${post.id}">${escapeHtml(post.title)}</a></td>
                    <td>${categoryName}</td>
                    <td><span class="status-badge ${statusClass}">${statusText}</span></td>
                    <td>${formatDate(post.updated_at)}</td>
                    <td class="actions-col">
                        <a class="btn btn-ghost btn-small" href="/editor/${post.id}">Edit</a>
                        ${post.is_published ? `<a class="btn btn-ghost btn-small" href="/post/${post.slug}" target="_blank" rel="noopener">View</a>` : ""}
                        <button class="btn btn-ghost btn-small" data-action="toggle" data-id="${post.id}" data-published="${post.is_published}">
                            ${post.is_published ? "Unpublish" : "Publish"}
                        </button>
                        <button class="btn btn-danger btn-small" data-action="delete" data-id="${post.id}">Delete</button>
                    </td>
                </tr>
            `;
        })
        .join("");

    tbody.querySelectorAll('[data-action="toggle"]').forEach((btn) => {
        btn.addEventListener("click", () => togglePublish(btn.dataset.id, btn.dataset.published === "true"));
    });
    tbody.querySelectorAll('[data-action="delete"]').forEach((btn) => {
        btn.addEventListener("click", () => deletePostFromDashboard(btn.dataset.id));
    });
}

function renderPagination(page, pages) {
    const nav = document.getElementById("dashboard-pagination");
    if (pages <= 1) {
        nav.innerHTML = "";
        return;
    }
    nav.innerHTML = `
        <button class="btn btn-ghost" id="dash-prev" ${page <= 1 ? "disabled" : ""}><- Previous</button>
        <span class="pagination-status">Page ${page} of ${pages}</span>
        <button class="btn btn-ghost" id="dash-next" ${page >= pages ? "disabled" : ""}>Next -></button>
    `;
    const prevBtn = document.getElementById("dash-prev");
    const nextBtn = document.getElementById("dash-next");
    if (prevBtn) prevBtn.addEventListener("click", () => { dashboardState.page -= 1; loadDashboardPosts(); });
    if (nextBtn) nextBtn.addEventListener("click", () => { dashboardState.page += 1; loadDashboardPosts(); });
}

async function loadDashboardPosts() {
    const tbody = document.getElementById("posts-table-body");
    tbody.innerHTML = '<tr><td colspan="5" class="table-loading">Loading posts...</td></tr>';

    const params = new URLSearchParams({
        page: String(dashboardState.page),
        per_page: String(dashboardState.perPage),
        published_only: "false",
    });
    if (dashboardState.search) params.set("q", dashboardState.search);

    try {
        const data = await apiRequest(`/posts?${params.toString()}`);
        let items = data.items;
        if (dashboardState.status === "published") items = items.filter((p) => p.is_published);
        if (dashboardState.status === "draft") items = items.filter((p) => !p.is_published);

        renderTableRows(items);
        renderPagination(data.page, data.pages);

        const publishedCount = data.items.filter((p) => p.is_published).length;
        renderStats(data.total, publishedCount);
    } catch (err) {
        tbody.innerHTML = `<tr><td colspan="5" class="table-loading">Could not load posts: ${escapeHtml(err.message)}</td></tr>`;
    }
}

async function togglePublish(postId, currentlyPublished) {
    try {
        await apiRequest(`/posts/${postId}`, {
            method: "PATCH",
            body: { is_published: !currentlyPublished },
        });
        showToast(currentlyPublished ? "Post unpublished." : "Post published.", "success");
        loadDashboardPosts();
    } catch (err) {
        showToast(`Could not update post: ${err.message}`, "error");
    }
}

async function deletePostFromDashboard(postId) {
    const confirmed = window.confirm("Delete this post permanently? This cannot be undone.");
    if (!confirmed) return;
    try {
        await apiRequest(`/posts/${postId}`, { method: "DELETE" });
        showToast("Post deleted.", "success");
        loadDashboardPosts();
    } catch (err) {
        showToast(`Could not delete post: ${err.message}`, "error");
    }
}

document.addEventListener("DOMContentLoaded", function () {
    if (!document.getElementById("posts-table")) return;

    loadDashboardPosts();

    let debounceTimer;
    document.getElementById("dashboard-search").addEventListener("input", (e) => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            dashboardState.search = e.target.value.trim();
            dashboardState.page = 1;
            loadDashboardPosts();
        }, 300);
    });

    document.getElementById("dashboard-status-filter").addEventListener("change", (e) => {
        dashboardState.status = e.target.value;
        loadDashboardPosts();
    });
});
