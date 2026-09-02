// =========================================================
// SUBTRACK JAVASCRIPT
// =========================================================


// ================= MODAL =================

function openForm() {

    const modal = document.getElementById("subscriptionModal");

    if (modal) {

        modal.style.display = "flex";

        document.body.style.overflow = "hidden";

    }
}


function closeForm() {

    const modal = document.getElementById("subscriptionModal");

    if (modal) {

        modal.style.display = "none";

        document.body.style.overflow = "auto";

    }
}


// Close modal when clicking outside

window.addEventListener("click", function(event) {

    const modal =
        document.getElementById("subscriptionModal");

    if (event.target === modal) {

        closeForm();

    }

});


// Close modal using ESC

document.addEventListener("keydown", function(event) {

    if (event.key === "Escape") {

        closeForm();

        closeNotifications();

    }

});


// =========================================================
// SEARCH + FILTER
// =========================================================

function filterSubscriptions() {

    const searchInput =
        document.getElementById("searchInput");

    const categoryFilter =
        document.getElementById("categoryFilter");

    const statusFilter =
        document.getElementById("statusFilter");

    const items =
        document.querySelectorAll(".subscription-item");

    const noResults =
        document.getElementById("noResults");


    const searchText =
        searchInput.value.toLowerCase().trim();

    const category =
        categoryFilter.value;

    const status =
        statusFilter.value;


    let visibleCount = 0;


    items.forEach(function(item) {

        const name =
            item.dataset.name;

        const itemCategory =
            item.dataset.category;

        const itemStatus =
            item.dataset.status;


        const matchesSearch =
            name.includes(searchText);

        const matchesCategory =
            category === "all" ||
            itemCategory === category;

        const matchesStatus =
            status === "all" ||
            itemStatus === status;


        if (
            matchesSearch &&
            matchesCategory &&
            matchesStatus
        ) {

            item.style.display = "grid";

            visibleCount++;

        } else {

            item.style.display = "none";

        }

    });


    if (noResults) {

        if (visibleCount === 0 && items.length > 0) {

            noResults.style.display = "block";

        } else {

            noResults.style.display = "none";

        }

    }

}


// =========================================================
// DELETE CONFIRMATION
// =========================================================

function confirmDelete() {

    return confirm(
        "Are you sure you want to delete this subscription?"
    );

}


// =========================================================
// NOTIFICATIONS
// =========================================================

async function loadNotifications() {

    try {

        const response =
            await fetch("/notifications");

        const data =
            await response.json();


        const count =
            document.getElementById("notificationCount");

        const content =
            document.getElementById("notificationContent");


        count.textContent = data.length;


        if (data.length === 0) {

            content.innerHTML =
                "<p>No new notifications.</p>";

            return;

        }


        content.innerHTML = "";


        data.forEach(function(notification) {

            const div =
                document.createElement("div");


            div.className =
                "notification-item " +
                notification.type;


            div.innerHTML = `
                <strong>${notification.name}</strong>
                <p>${notification.message}</p>
            `;


            content.appendChild(div);

        });

    }

    catch (error) {

        console.error(
            "Notification error:",
            error
        );

    }

}


// =========================================================
// SHOW NOTIFICATIONS
// =========================================================

function showNotifications() {

    const panel =
        document.getElementById("notificationPanel");


    if (panel.style.display === "block") {

        closeNotifications();

    } else {

        panel.style.display = "block";

        loadNotifications();

    }

}


function closeNotifications() {

    const panel =
        document.getElementById("notificationPanel");


    if (panel) {

        panel.style.display = "none";

    }

}


// =========================================================
// PAGE LOAD
// =========================================================

document.addEventListener(
    "DOMContentLoaded",
    function() {

        loadNotifications();

    }
);