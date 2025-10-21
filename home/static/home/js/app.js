document.addEventListener("DOMContentLoaded", () => {
  /* ================================
     🌍 LEAFLET 2D MAP (Gunbalanya)
     ================================ */
  const mapDiv = document.getElementById("leaflet-map");

  if (mapDiv && typeof L !== "undefined") {
    const map = L.map("leaflet-map").setView([-12.325, 133.05], 8);

    // 🗺️ Base layer
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: "&copy; OpenStreetMap contributors",
      maxZoom: 18,
    }).addTo(map);

    // 📍 Key places
    const places = [
      {
        name: "Darwin",
        coords: [-12.4634, 130.8456],
        desc: "Capital of Northern Territory",
      },
      {
        name: "Injalak Arts Centre",
        coords: [-12.325, 133.05],
        desc: "Located in Gunbalanya (Oenpelli)",
      },
      {
        name: "Mandilbareng (Mardbabay)",
        coords: [-12.6, 132.8],
        desc: "Rock art site",
      },
    ];

    // 📌 Add markers
    places.forEach((place) => {
      L.marker(place.coords)
        .addTo(map)
        .bindPopup(`<b>${place.name}</b><br>${place.desc}`);
    });
  }

  /* =======================================
     🗻 3D MAP (Local BabylonJS iframe)
     ======================================= */
  // 👇 Do NOT create a new iframe — use the one already in HTML
  const existingMapFrame = document.querySelector("#three-demo iframe");

  if (existingMapFrame) {
    // Ensure it loads your local BabylonJS map
    existingMapFrame.src = "/static/home/3d-map/index.html";
    existingMapFrame.title = "3D Terrain — Gunbalanya, Injalak Arts Centre";
  }

  /* =====================================================
     🧹 Clean up any leftover 3D-Mapper promotional embeds
     ===================================================== */
  const mapperFrames = document.querySelectorAll('iframe[src*="3d-mapper.com"]');
  mapperFrames.forEach((frame) => frame.remove());
});
