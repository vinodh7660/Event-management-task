const eventForm = document.getElementById("eventForm");
const eventTable = document.getElementById("eventTable");
const message = document.getElementById("message");


// =====================================================
// MESSAGE
// =====================================================

function showMessage(text, type = "success") {

    message.innerHTML = `
        <div class="${type}">
            ${text}
        </div>
    `;

    setTimeout(() => {
        message.innerHTML = "";
    }, 3000);
}


// =====================================================
// ADD EVENT
// =====================================================

eventForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const data = {

        event_name:
            document.getElementById("event_name").value,

        event_type:
            document.getElementById("event_type").value,

        event_date:
            document.getElementById("event_date").value,

        event_time:
            document.getElementById("event_time").value,

        location:
            document.getElementById("location").value,

        capacity:
            Number(document.getElementById("capacity").value),

        description:
            document.getElementById("description").value
    };


    try {

        const response = await fetch("/events/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });


        const result = await response.json();


        if (!response.ok) {

            throw new Error(
                result.detail || "Failed to add event"
            );

        }


        showMessage(
            "Event added successfully!"
        );

        eventForm.reset();

        loadEvents();

    } catch (error) {

        showMessage(
            error.message,
            "error"
        );

    }

});


// =====================================================
// LOAD EVENTS
// =====================================================

async function loadEvents() {

    const response =
        await fetch("/events/");

    const events =
        await response.json();

    displayEvents(events);
}


// =====================================================
// DISPLAY EVENTS
// =====================================================

function displayEvents(events) {

    eventTable.innerHTML = "";

    if (events.length === 0) {

        eventTable.innerHTML = `
            <tr>
                <td colspan="9">
                    No events found
                </td>
            </tr>
        `;

        return;
    }


    events.forEach(event => {

        eventTable.innerHTML += `

            <tr>

                <td>${event.event_id}</td>

                <td>${event.event_name}</td>

                <td>${event.event_type}</td>

                <td>${event.event_date}</td>

                <td>${event.event_time}</td>

                <td>${event.location}</td>

                <td>${event.capacity}</td>

                <td>${event.description || ""}</td>

                <td>

                    <button
                        class="edit-btn"
                        onclick="openEdit(${event.event_id})"
                    >
                        Edit
                    </button>

                    <button
                        class="delete-btn"
                        onclick="deleteEvent(${event.event_id})"
                    >
                        Delete
                    </button>

                </td>

            </tr>

        `;

    });

}


// =====================================================
// SEARCH
// =====================================================

async function searchEvents() {

    const name =
        document.getElementById("searchName").value.trim();


    if (!name) {

        loadEvents();

        return;

    }


    const response =
        await fetch(
            `/events/search?name=${encodeURIComponent(name)}`
        );


    const events =
        await response.json();

    displayEvents(events);

}


// =====================================================
// UPCOMING
// =====================================================

async function loadUpcoming() {

    const response =
        await fetch("/events/upcoming");

    const events =
        await response.json();

    displayEvents(events);

}


// =====================================================
// AVAILABLE
// =====================================================

async function loadAvailable() {

    const response =
        await fetch("/events/available");

    const events =
        await response.json();

    displayEvents(events);

}


// =====================================================
// OPEN EDIT MODAL
// =====================================================

async function openEdit(id) {

    const response =
        await fetch(`/events/${id}`);

    const event =
        await response.json();


    document.getElementById("edit_event_id").value =
        event.event_id;

    document.getElementById("edit_event_name").value =
        event.event_name;

    document.getElementById("edit_event_type").value =
        event.event_type;

    document.getElementById("edit_event_date").value =
        event.event_date;

    document.getElementById("edit_event_time").value =
        event.event_time.substring(0, 5);

    document.getElementById("edit_location").value =
        event.location;

    document.getElementById("edit_capacity").value =
        event.capacity;

    document.getElementById("edit_description").value =
        event.description || "";


    document.getElementById("editModal")
        .style.display = "block";

}


// =====================================================
// CLOSE MODAL
// =====================================================

function closeModal() {

    document.getElementById("editModal")
        .style.display = "none";

}


// =====================================================
// UPDATE EVENT
// =====================================================

document.getElementById("editEventForm")
.addEventListener("submit", async function(event) {

    event.preventDefault();


    const id =
        document.getElementById("edit_event_id").value;


    const data = {

        event_name:
            document.getElementById("edit_event_name").value,

        event_type:
            document.getElementById("edit_event_type").value,

        event_date:
            document.getElementById("edit_event_date").value,

        event_time:
            document.getElementById("edit_event_time").value,

        location:
            document.getElementById("edit_location").value,

        capacity:
            Number(
                document.getElementById("edit_capacity").value
            ),

        description:
            document.getElementById("edit_description").value
    };


    const response =
        await fetch(`/events/${id}`, {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });


    const result =
        await response.json();


    if (!response.ok) {

        showMessage(
            result.detail || "Update failed",
            "error"
        );

        return;

    }


    showMessage(
        "Event updated successfully!"
    );

    closeModal();

    loadEvents();

});


// =====================================================
// DELETE EVENT
// =====================================================

async function deleteEvent(id) {

    if (!confirm(
        "Are you sure you want to delete this event?"
    )) {

        return;

    }


    const response =
        await fetch(`/events/${id}`, {

            method: "DELETE"

        });


    const result =
        await response.json();


    if (!response.ok) {

        showMessage(
            result.detail || "Delete failed",
            "error"
        );

        return;

    }


    showMessage(
        "Event deleted successfully!"
    );

    loadEvents();

}


// INITIAL LOAD

loadEvents();