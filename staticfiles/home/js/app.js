document.addEventListener("DOMContentLoaded", () => {
  // --- Leaflet 2D Map ---
  const mapDiv = document.getElementById("leaflet-map");
  if (mapDiv && typeof L !== "undefined") {
    const map = L.map("leaflet-map").setView([-12.325, 133.05], 8);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: "&copy; OpenStreetMap contributors",
    }).addTo(map);

    const places = [
      { name: "Darwin", coords: [-12.4634, 130.8456], desc: "Capital of NT" },
      { name: "Injalak Arts Centre", coords: [-12.325, 133.05], desc: "Gunbalanya (Oenpelli)" },
      { name: "Mandilbareng (Mardbabay)", coords: [-12.6, 132.8], desc: "Rock art site" },
    ];

    places.forEach(p => {
      L.marker(p.coords)
        .addTo(map)
        .bindPopup(`<b>${p.name}</b><br>${p.desc}`);
    });
  }

  // --- 3D MAP (working embed) ---
  const threeDemo = document.getElementById("three-demo");
  if (threeDemo) {
    const iframe = document.createElement("iframe");
    iframe.src = "https://3d-mapper.com/embed/N1B6PO7A"; // Replace with your own embed
    iframe.loading = "lazy";
    iframe.allowFullscreen = true;
    iframe.style.width = "95%";
    iframe.style.maxWidth = "1000px";
    iframe.style.height = "550px";
    iframe.style.border = "none";
    iframe.style.borderRadius = "10px";
    iframe.style.boxShadow = "0 4px 12px rgba(0,0,0,0.3)";
    iframe.style.display = "block";
    iframe.style.margin = "40px auto";
    threeDemo.appendChild(iframe);
  }
});
