const form = document.getElementById("recommendationForm");
const results = document.getElementById("results");
const message = document.getElementById("message");
const loader = document.getElementById("loader");
const themeToggle = document.getElementById("themeToggle");
const totalSongsCount = document.getElementById("totalSongsCount");
const hindiSongsCount = document.getElementById("hindiSongsCount");
const insightPanel = document.getElementById("insightPanel");
const presetChips = document.querySelectorAll(".preset-chip");
const searchInput = document.getElementById("searchSongs");
const sortSelect = document.getElementById("sortBy");
const clearFiltersButton = document.getElementById("clearFilters");
const showAllSongsButton = document.getElementById("showAllSongs");
const DEFAULT_IMAGE_URL = "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80";
let currentRecommendations = [];
let favoriteSongs = [];

function escapeHtml(value) {
  return String(value || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function getSongImage(song) {
  return song.image_url || DEFAULT_IMAGE_URL;
}

function getStoredFavorites() {
  try {
    return JSON.parse(localStorage.getItem("moodtunes-favorites") || "[]");
  } catch {
    return [];
  }
}

function saveFavorites() {
  localStorage.setItem("moodtunes-favorites", JSON.stringify(favoriteSongs));
}

function toggleFavorite(songName) {
  if (favoriteSongs.includes(songName)) {
    favoriteSongs = favoriteSongs.filter((item) => item !== songName);
  } else {
    favoriteSongs.push(songName);
  }
  saveFavorites();
  renderSongs(currentRecommendations);
}

function getFilteredSongs(songs) {
  const searchTerm = searchInput?.value.trim().toLowerCase() || "";
  let filtered = [...songs];

  if (searchTerm) {
    filtered = filtered.filter((song) => `${song.song_name} ${song.singer}`.toLowerCase().includes(searchTerm));
  }

  switch (sortSelect?.value) {
    case "energy":
      filtered.sort((a, b) => (a.energy || "").localeCompare(b.energy || ""));
      break;
    case "language":
      filtered.sort((a, b) => (a.language || "").localeCompare(b.language || ""));
      break;
    case "artist":
      filtered.sort((a, b) => (a.singer || "").localeCompare(b.singer || ""));
      break;
    default:
      filtered.sort((a, b) => (Number(b.match_percentage) || 0) - (Number(a.match_percentage) || 0));
  }

  return filtered;
}

function renderSongs(songs) {
  currentRecommendations = Array.isArray(songs) ? songs : [];
  results.innerHTML = "";

  if (!currentRecommendations.length) {
    message.textContent = "No songs found. Try changing your preferences.";
    message.classList.remove("hidden");
    insightPanel.innerHTML = "";
    return;
  }

  const displaySongs = getFilteredSongs(currentRecommendations);
  message.classList.add("hidden");
  results.innerHTML = displaySongs.map((song) => `
    <article class="song-card">
      <div class="card-visual">
        <img src="${escapeHtml(getSongImage(song))}" alt="${escapeHtml(song.song_name)} poster" loading="lazy">
        <span class="card-badge">${escapeHtml(song.language || "Music")}</span>
        <button class="favorite-button ${favoriteSongs.includes(song.song_name) ? "active" : ""}" data-song-name="${escapeHtml(song.song_name)}" type="button" aria-label="Save ${escapeHtml(song.song_name)}">${favoriteSongs.includes(song.song_name) ? "★" : "☆"}</button>
      </div>
      <div class="song-body">
        <div class="song-headline">
          <h3>${escapeHtml(song.song_name)}</h3>
          <p>${escapeHtml(song.singer)}</p>
        </div>
        <div class="badge-row">
          <span class="badge">${escapeHtml(song.mood)}</span>
          <span class="badge match">${escapeHtml(song.match_percentage || 0)}% match</span>
        </div>
        <div class="song-meta">
          <span>${escapeHtml(song.type || "Music")}</span>
          <span>${escapeHtml(song.purpose || "Vibe")}</span>
          <span>${escapeHtml(song.energy || "Balanced")}</span>
        </div>
        <p class="results-summary">${escapeHtml(song.reason || "Curated for your vibe")}</p>
        <div class="listen-row">
          <a href="${escapeHtml(song.youtube_link)}" target="_blank" rel="noopener">YouTube</a>
          <a href="${escapeHtml(song.spotify_link)}" target="_blank" rel="noopener">Spotify</a>
        </div>
      </div>
    </article>
  `).join("");

  document.querySelectorAll(".favorite-button").forEach((button) => {
    button.addEventListener("click", () => toggleFavorite(button.dataset.songName));
  });

  const firstSong = displaySongs[0] || {};
  insightPanel.innerHTML = `
    <strong>Why this mix works:</strong> ${escapeHtml(firstSong.reason || "A confident match for your selected mood and purpose.")}<br>
    <span>Energy: ${escapeHtml(firstSong.energy || "Balanced")}</span> • <span>Popularity: ${escapeHtml(firstSong.popularity || "Classic")}</span> • <span>Favorites: ${favoriteSongs.length}</span>
  `;
}

async function refreshStatistics() {
  if (!totalSongsCount || !hindiSongsCount) {
    return;
  }

  try {
    const response = await fetch("/songs");
    const data = await response.json();
    const songs = Array.isArray(data.songs) ? data.songs : [];
    totalSongsCount.textContent = songs.length;
    hindiSongsCount.textContent = songs.filter((song) => String(song.language || "").toLowerCase() === "hindi").length;
  } catch {
    // keep server-rendered counts if fetch fails
  }
}

function setTheme(theme) {
  document.documentElement.classList.toggle("light-theme", theme === "light");
  themeToggle.textContent = theme === "light" ? "Dark" : "Light";
  localStorage.setItem("moodtunes-theme", theme);
}

function initTheme() {
  const savedTheme = localStorage.getItem("moodtunes-theme") || "dark";
  setTheme(savedTheme);
}

themeToggle?.addEventListener("click", () => {
  const isLight = document.documentElement.classList.toggle("light-theme");
  setTheme(isLight ? "light" : "dark");
});

presetChips.forEach((chip) => {
  chip.addEventListener("click", () => {
    document.getElementById("mood").value = chip.dataset.mood || "";
    document.getElementById("language").value = chip.dataset.language || "";
    document.getElementById("type").value = chip.dataset.type || "";
    document.getElementById("purpose").value = chip.dataset.purpose || "";
  });
});

searchInput?.addEventListener("input", () => renderSongs(currentRecommendations));
sortSelect?.addEventListener("change", () => renderSongs(currentRecommendations));
clearFiltersButton?.addEventListener("click", () => {
  searchInput.value = "";
  sortSelect.value = "match";
  renderSongs(currentRecommendations);
});
showAllSongsButton?.addEventListener("click", async () => {
  results.innerHTML = "";
  insightPanel.innerHTML = "";
  message.classList.add("hidden");
  loader.classList.remove("hidden");

  try {
    const response = await fetch("/songs");
    const data = await response.json();
    const songs = Array.isArray(data.songs) ? data.songs : [];
    renderSongs(songs.map((song) => ({ ...song, match_percentage: 100, reason: "Full catalog view" })));
  } catch (error) {
    message.textContent = error.message;
    message.classList.remove("hidden");
  } finally {
    loader.classList.add("hidden");
  }
});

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
  insightPanel.innerHTML = "";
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

favoriteSongs = getStoredFavorites();
initTheme();
refreshStatistics();
