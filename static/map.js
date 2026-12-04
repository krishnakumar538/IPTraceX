function initializeMap(latitude, longitude) {

    const map = L.map("map").setView(
        [latitude, longitude],
        5
    );

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution: "&copy; OpenStreetMap contributors"
        }
    ).addTo(map);

    L.marker([latitude, longitude])
        .addTo(map)
        .bindPopup("Approximate IP location")
        .openPopup();
}
