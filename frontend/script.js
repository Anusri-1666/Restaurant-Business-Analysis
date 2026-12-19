
const API_URL = "";

// Convert special characters to safe HTML
function escapeHTML(value) {
    return String(value ?? "-").replace(/[&<>"']/g, function (character) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        }[character];
    });
}

// Load project summary
async function loadSummary() {
    try {
        const response = await fetch(`${API_URL}/api/summary`);

        if (!response.ok) throw new Error("Summary API failed");

        const data = await response.json();

        document.getElementById("totalRestaurants").textContent =
            Number(data.total_restaurants).toLocaleString("en-IN");

        document.getElementById("averageRating").textContent =
            data.average_rating + " / 5";

        document.getElementById("averageCost").textContent =
            "₹" + Number(data.average_cost).toLocaleString("en-IN");

    } catch (error) {
        console.error("Error loading summary:", error);
    }
}

// Load customer sentiment information
async function loadSentiment() {
    try {
        const response = await fetch(`${API_URL}/api/sentiment`);

        if (!response.ok) throw new Error("Sentiment API failed");

        const data = await response.json();

        const container = document.getElementById("sentimentData");

        container.innerHTML = data.map(item => `
            <div class="summary-card">
                <h3>${escapeHTML(item.sentiment)} Reviews</h3>
                <p>${Number(item.percentage).toFixed(2)}%</p>
                <small>${Number(item.total_reviews).toLocaleString("en-IN")} reviews</small>
            </div>
        `).join("");

    } catch (error) {
        console.error("Error loading sentiment:", error);
    }
}

// Load restaurant records
async function loadRestaurants(search = "") {
    try {
        const response = await fetch(
            `${API_URL}/api/restaurants?search=${encodeURIComponent(search)}`
        );

        if (!response.ok) throw new Error("Restaurant API failed");

        const data = await response.json();
        const table = document.getElementById("restaurantTable");

        if (data.length === 0) {
            table.innerHTML =
                '<tr><td colspan="7">No restaurants found.</td></tr>';
            return;
        }

        table.innerHTML = data.map(restaurant => `
            <tr>
                <td>${escapeHTML(restaurant.name)}</td>
                <td>${escapeHTML(restaurant.location)}</td>
                <td>${escapeHTML(restaurant.cuisines)}</td>
                <td>${restaurant.rate ?? "-"}</td>
                <td>${restaurant.votes ?? "-"}</td>
                <td>${restaurant.average_cost == null
                    ? "-"
                    : "₹" + Number(restaurant.average_cost).toLocaleString("en-IN")}</td>
                <td>${restaurant.online_order == 1 ? "Yes" : "No"}</td>
            </tr>
        `).join("");

    } catch (error) {
        console.error("Error loading restaurants:", error);
        document.getElementById("restaurantTable").innerHTML =
            '<tr><td colspan="7">Unable to load restaurant data.</td></tr>';
    }
}

// Search restaurants by name
function searchRestaurants() {
    const searchValue = document.getElementById("searchInput").value;
    loadRestaurants(searchValue);
}

// Load dashboard information
window.onload = function () {
    loadSummary();
    loadSentiment();
    loadRestaurants();
};
