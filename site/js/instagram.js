// Instagram section at the bottom of the home pages. Stays hidden until INSTAGRAM (the profile address)
// is filled in js/layout.js; shows the posts listed in IG_POSTS as live previews.
(function () {
  var box = document.getElementById("instagram");
  if (!box || typeof INSTAGRAM === "undefined" || !INSTAGRAM) return;
  var it = document.body.dataset.lang === "it";
  var handle = INSTAGRAM.replace(/[?#].*$/, "").replace(/\/+$/, "").split("/").pop();
  var link = document.getElementById("ig-link");
  link.href = INSTAGRAM;
  link.textContent = (it ? "Seguici su " : "Follow ") + "@" + handle;
  var grid = document.getElementById("ig-grid");
  var posts = (typeof IG_POSTS !== "undefined" && IG_POSTS) || [];
  posts.slice(0, 6).forEach(function (u) {
    var clean = String(u).replace(/[?#].*$/, "").replace(/\/+$/, "");
    if (!/^https:\/\/(www\.)?instagram\.com\/(p|reel)\/[\w-]+$/.test(clean)) return;
    var f = document.createElement("iframe");
    f.src = clean + "/embed";
    f.loading = "lazy";
    f.title = it ? "Post di Instagram" : "Instagram post";
    f.setAttribute("scrolling", "no");
    f.setAttribute("allowtransparency", "true");
    grid.appendChild(f);
  });
  if (!grid.children.length) grid.hidden = true;
  box.hidden = false;
})();