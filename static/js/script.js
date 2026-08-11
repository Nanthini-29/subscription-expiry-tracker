/* =====================================================
   SUBTRACK JAVASCRIPT
===================================================== */


document.addEventListener("DOMContentLoaded", function () {

    const modal =
        document.getElementById("subscriptionModal");

    const searchInput =
        document.getElementById("searchInput");

    const categoryFilter =
        document.getElementById("categoryFilter");

    const statusFilter =
        document.getElementById("statusFilter");


    /* =================================================
       OPEN MODAL
    ================================================= */

    window.openForm = function () {

        if (modal) {

            modal.style.display = "flex";

            document.body.style.overflow = "hidden";

        }

    };


    /* =================================================
       CLOSE MODAL
    ================================================= */

    window.closeForm = function () {

        if (modal) {

            modal.style.display = "none";

            document.body.style.overflow = "auto";

        }

    };


    /* =================================================
       CLICK OUTSIDE MODAL
    ================================================= */

    if (modal) {

        modal.addEventListener(
            "click",
            function (event) {

                if (event.target === modal) {

                    closeForm();

                }

            }
        );

    }


    /* =================================================
       ESC KEY CLOSE MODAL
    ================================================= */

    document.addEventListener(
        "keydown",
        function (event) {

            if (event.key === "Escape") {

                closeForm();

            }

        }
    );


    /* =================================================
       SEARCH + FILTER
    ================================================= */

    window.filterSubscriptions = function () {

        const searchValue =
            searchInput.value
            .toLowerCase()
            .trim();


        const selectedCategory =
            categoryFilter.value;


        const selectedStatus =
            statusFilter.value;


        const items =
            document.querySelectorAll(
                ".subscription-item"
            );


        const noResults =
            document.getElementById(
                "noResults"
            );


        let visibleCount = 0;


        items.forEach(function (item) {

            const name =
                item.dataset.name;

            const category =
                item.dataset.category;

            const status =
                item.dataset.status;


            const matchesSearch =
                name.includes(searchValue);


            const matchesCategory =
                selectedCategory === "all" ||
                category === selectedCategory;


            const matchesStatus =
                selectedStatus === "all" ||
                status === selectedStatus;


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

            if (visibleCount === 0) {

                noResults.style.display = "block";

            } else {

                noResults.style.display = "none";

            }

        }

    };


    /* =================================================
       BROWSER NOTIFICATIONS
    ================================================= */

    window.enableNotifications = function () {

        if (!("Notification" in window)) {

            alert(
                "Your browser does not support notifications."
            );

            return;

        }


        Notification.requestPermission()
            .then(function (permission) {

                if (permission === "granted") {

                    new Notification(
                        "SubTrack Notifications Enabled 🔔",
                        {
                            body:
                                "You will receive reminders about subscription expiries."
                        }
                    );

                }

                else if (permission === "denied") {

                    alert(
                        "Notifications are blocked. Please allow notifications in your browser settings."
                    );

                }

            });

    };


    /* =================================================
       EXPIRY NOTIFICATION CHECK
    ================================================= */

    function checkExpiryNotifications() {

        if (!("Notification" in window)) {

            return;

        }


        if (Notification.permission !== "granted") {

            return;

        }


        const warningItems =
            document.querySelectorAll(
                ".warning-status"
            );


        if (warningItems.length > 0) {

            new Notification(
                "SubTrack Expiry Reminder ⏳",
                {
                    body:
                        "You have " +
                        warningItems.length +
                        " subscription(s) expiring within 7 days."
                }
            );

        }

    }


    /* =================================================
       SET TODAY AS DEFAULT START DATE
    ================================================= */

    const startDate =
        document.getElementById(
            "start_date"
        );


    if (startDate) {

        const today =
            new Date()
            .toISOString()
            .split("T")[0];

        startDate.value = today;

    }


    /* =================================================
       EXPIRY DATE VALIDATION
    ================================================= */

    const subscriptionForm =
        document.querySelector(
            "#subscriptionModal form"
        );


    if (subscriptionForm) {

        subscriptionForm.addEventListener(
            "submit",
            function (event) {

                const startDate =
                    document.getElementById(
                        "start_date"
                    ).value;


                const expiryDate =
                    document.getElementById(
                        "expiry_date"
                    ).value;


                if (
                    expiryDate &&
                    startDate &&
                    expiryDate < startDate
                ) {

                    event.preventDefault();

                    alert(
                        "Expiry date cannot be before the start date."
                    );

                }

            }
        );

    }


    /* =================================================
       INITIAL FILTER
    ================================================= */

    filterSubscriptions();


    /* =================================================
       CHECK NOTIFICATIONS
    ================================================= */

    setTimeout(
        checkExpiryNotifications,
        1500
    );

});