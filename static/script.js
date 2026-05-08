const form = document.getElementById("recommendationForm");
const results = document.getElementById("results");
const message = document.getElementById("message");
const loader = document.getElementById("loader");

function escapeHtml(value) {
  return String(value || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function renderSongs(songs) {
  results.innerHTML = "";

  if (!songs.length) {
    message.textContent = "No songs found. Try changing your preferences.";
    message.classList.remove("hidden");
    return;
  }

  message.classList.add("hidden");
  results.innerHTML = songs.map((song) => `
    <article class="song-card">
      <img src="${escapeHtml(song.image_url)}" alt="${escapeHtml(song.song_name)} poster" loading="lazy">
      <div class="song-body">
        <h3>${escapeHtml(song.song_name)}</h3>
        <p>${escapeHtml(song.singer)}</p>
        <div class="badge-row">
          <span class="badge">${escapeHtml(song.mood)}</span>
          <span class="badge match">${escapeHtml(song.match_percentage || 0)}% match</span>
        </div>
        <div class="listen-row">
          <a href="${escapeHtml(song.youtube_link)}" target="_blank" rel="noopener">YouTube</a>
          <a href="${escapeHtml(song.spotify_link)}" target="_blank" rel="noopener">Spotify</a>
        </div>
      </div>
    </article>
  `).join("");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const payload = {
    artist: document.getElementById("artist").value,
    mood: document.getElementById("mood").value,
    language: document.getElementById("language").value,
    type: document.getElementById("type").value,
    purpose: document.getElementById("purpose").value
  };

  results.innerHTML = "";
  message.classList.add("hidden");
  loader.classList.remove("hidden");

  try {
    await new Promise((resolve) => setTimeout(resolve, 700));
    const response = await fetch("/recommend", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Something went wrong.");
    }

    renderSongs(data.recommendations || []);
  } catch (error) {
    results.innerHTML = "";
    message.textContent = error.message;
    message.classList.remove("hidden");
  } finally {
    loader.classList.add("hidden");
  }
});
