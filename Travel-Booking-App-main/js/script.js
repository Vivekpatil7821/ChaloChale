// =========================
// Filter Function (Destinations & Packages)
// =========================

var items = document.querySelectorAll(".item");

function filterItems() {

    var search = document.getElementById("searchBox").value.toLowerCase();
    var category = document.getElementById("categoryFilter").value;
    var price = document.getElementById("priceFilter").value;
    var rating = document.getElementById("ratingFilter").value;
    var duration = document.getElementById("durationFilter").value;

    var visible = 0;

    items.forEach(function (item) {

        var p = Number(item.dataset.price);
        var d = Number(item.dataset.days);
        var show = true;

        if (search && item.dataset.name.indexOf(search) === -1) show = false;
        if (category && item.dataset.category !== category) show = false;
        if (rating && Number(item.dataset.rating) < Number(rating)) show = false;

        if (price === "lo" && p >= 50000) show = false;
        if (price === "mid" && (p < 50000 || p > 100000)) show = false;
        if (price === "hi" && p <= 100000) show = false;

        if (duration === "s" && d > 3) show = false;
        if (duration === "m" && (d < 4 || d > 7)) show = false;
        if (duration === "l" && d < 8) show = false;
        if (duration === "xl" && d < 15) show = false;

        item.classList.toggle("d-none", !show);

        if (show) visible++;

    });

    document.getElementById("noResults").classList.toggle("d-none", visible > 0);

}

function resetFilters() {

    ["searchBox", "categoryFilter", "priceFilter", "ratingFilter", "durationFilter"].forEach(function (id) {
        document.getElementById(id).value = "";
    });

    filterItems();

}

if (document.getElementById("searchBox")) {

    ["searchBox", "categoryFilter", "priceFilter", "ratingFilter", "durationFilter"].forEach(function (id) {
        document.getElementById(id).addEventListener("input", filterItems);
    });

    document.getElementById("resetBtn").addEventListener("click", resetFilters);
    document.getElementById("clearBtn").addEventListener("click", resetFilters);

    // Search coming from home page (?q=Goa)
    var q = new URLSearchParams(window.location.search).get("q") ||
            new URLSearchParams(window.location.search).get("dest");

    if (q) {
        document.getElementById("searchBox").value = q;
    }

    filterItems();

}


// =========================
// Heart (Save) Buttons
// =========================

document.querySelectorAll(".heart-btn").forEach(function (btn) {

    btn.addEventListener("click", function () {

        var icon = btn.querySelector("i");

        btn.classList.toggle("liked");
        icon.classList.toggle("fa-regular");
        icon.classList.toggle("fa-solid");

    });

});


// =========================
// Newsletter Form
// =========================

var newsletter = document.getElementById("newsletterForm");

if (newsletter) {

    newsletter.addEventListener("submit", function (e) {

        e.preventDefault();

        document.getElementById("newsletterMsg").textContent = "Thanks for subscribing!";

        newsletter.reset();

    });

}


// =========================
// Contact Enquiry Form
// =========================

var enquiry = document.getElementById("enquiryForm");

if (enquiry) {

    var trip = new URLSearchParams(window.location.search).get("trip");

    if (trip) {
        document.getElementById("destInput").value = trip;
    }

    enquiry.addEventListener("submit", function (e) {

        e.preventDefault();

        document.getElementById("successMsg").classList.remove("d-none");

        enquiry.reset();

    });

}


// =========================
// Explore Package Button (popup)
// =========================

document.querySelectorAll(".book-btn").forEach(function (btn) {

    btn.addEventListener("click", function (e) {

        e.preventDefault();

        var trip = btn.dataset.trip;

        alert("Proceeding to book " + trip);

        window.location.href = "contact.html?trip=" + encodeURIComponent(trip);

    });

});
