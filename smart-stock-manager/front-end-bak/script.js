// Sidebar navigation functionality
// Handles switching between sections in the dashboard
const navItems = document.querySelectorAll(".nav-item");
const sections = document.querySelectorAll(".section");

navItems.forEach(item => {
    item.addEventListener("click", () => {
        // Remove active class from all nav items
        navItems.forEach(n => n.classList.remove("active"));
        // Add active class to clicked item
        item.classList.add("active");

        // Get the target section ID
        const target = item.getAttribute("data-section");

        // Hide all sections and show the target section
        sections.forEach(sec => {
            if (sec.id === target) {
                sec.classList.add("visible");
            } else {
                sec.classList.remove("visible");
            }
        });
    });
});

// Simple table search functionality
// Filters table rows based on input in search fields
const searchInputs = document.querySelectorAll("input[data-target-table]");

searchInputs.forEach(input => {
    input.addEventListener("input", () => {
        // Get the target table body ID
        const tableId = input.getAttribute("data-target-table");
        const tbody = document.getElementById(tableId);
        if (!tbody) return;

        // Get the search filter (case-insensitive)
        const filter = input.value.toLowerCase().trim();
        // Get all rows in the table body
        const rows = tbody.getElementsByTagName("tr");

        // Loop through rows and show/hide based on filter
        for (let row of rows) {
            const text = row.innerText.toLowerCase();
            // Show row if it contains the filter text, hide otherwise
            row.style.display = text.includes(filter) ? "" : "none";
        }
    });
});
