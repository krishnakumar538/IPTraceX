let history = [];

async function lookupIP() {

    const ip = document.getElementById("ipInput").value.trim();
    const button = document.getElementById("searchBtn");
    const message = document.getElementById("message");

    if (!ip) {
        message.textContent = "Please enter an IP address.";
        return;
    }

    button.disabled = true;
    button.textContent = "ANALYZING...";
    message.textContent = "Connecting to intelligence service...";

    try {

        const response = await fetch("/lookup", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ip: ip})
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Lookup failed");
        }

        document.getElementById("ipResult").textContent = data.ip || "---";
        document.getElementById("countryResult").textContent = data.country || "Unknown";
        document.getElementById("cityResult").textContent = data.city || "Unknown";
        document.getElementById("ispResult").textContent = data.isp || "Unknown";

        document.getElementById("latitude").textContent = data.latitude ?? "---";
        document.getElementById("longitude").textContent = data.longitude ?? "---";
        document.getElementById("asn").textContent = data.asn ?? "---";
        document.getElementById("timezone").textContent = data.timezone || "---";

        history.unshift(data.ip);
        history = [...new Set(history)].slice(0, 10);

        document.getElementById("historyList").innerHTML =
            history.map(item =>
                `<div class="history-item">${escapeHTML(item)}</div>`
            ).join("");

        message.textContent = "Analysis completed successfully.";

    } catch (error) {

        message.textContent = error.message;

    } finally {

        button.disabled = false;
        button.textContent = "ANALYZE IP";
    }
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}
