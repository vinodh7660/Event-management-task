const registrationForm =
    document.getElementById("registrationForm");

const registrationTable =
    document.getElementById("registrationTable");

const message =
    document.getElementById("message");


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
// LOAD EVENTS
// =====================================================

async function loadEventDropdown() {

    const response =
        await fetch("/events/");

    const events =
        await response.json();


    const select =
        document.getElementById("event_id");

    select.innerHTML =
        `<option value="">Select Event</option>`;


    events.forEach(event => {

        select.innerHTML += `

            <option value="${event.event_id}">

                ${event.event_name}
                - ${event.event_date}

            </option>

        `;

    });

}


// =====================================================
// LOAD PARTICIPANTS
// =====================================================

async function loadParticipantDropdown() {

    const response =
        await fetch("/participants/");

    const participants =
        await response.json();


    const select =
        document.getElementById("participant_id");

    select.innerHTML =
        `<option value="">Select Participant</option>`;


    participants.forEach(participant => {

        select.innerHTML += `

            <option value="${participant.participant_id}">

                ${participant.name}
                (${participant.email})

            </option>

        `;

    });

}


// =====================================================
// ADD REGISTRATION
// =====================================================

registrationForm.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        const data = {

            event_id:
                Number(
                    document.getElementById(
                        "event_id"
                    ).value
                ),

            participant_id:
                Number(
                    document.getElementById(
                        "participant_id"
                    ).value
                ),

            registration_date:
                document.getElementById(
                    "registration_date"
                ).value,

            status:
                document.getElementById(
                    "status"
                ).value

        };


        try {

            const response =
                await fetch(
                    "/registrations/",
                    {

                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body:
                            JSON.stringify(data)

                    }
                );


            const result =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    result.detail ||
                    "Registration failed"
                );

            }


            showMessage(
                "Participant registered successfully!"
            );


            registrationForm.reset();

            loadRegistrations();

        } catch (error) {

            showMessage(
                error.message,
                "error"
            );

        }

    }
);


// =====================================================
// LOAD REGISTRATIONS
// =====================================================

async function loadRegistrations() {

    const response =
        await fetch("/registrations/");

    const registrations =
        await response.json();


    displayRegistrations(
        registrations
    );

}


// =====================================================
// DISPLAY
// =====================================================

function displayRegistrations(
    registrations
) {

    registrationTable.innerHTML = "";


    if (registrations.length === 0) {

        registrationTable.innerHTML = `

            <tr>

                <td colspan="6">
                    No registrations found
                </td>

            </tr>

        `;

        return;

    }


    registrations.forEach(registration => {

        const statusClass =
            registration.status === "Cancelled"
                ? "cancelled"
                : "registered";


        registrationTable.innerHTML += `

            <tr>

                <td>
                    ${registration.registration_id}
                </td>

                <td>
                    ${registration.event_name}
                </td>

                <td>
                    ${registration.participant_name}
                </td>

                <td>
                    ${registration.registration_date}
                </td>

                <td>
                    <span class="${statusClass}">
                        ${registration.status}
                    </span>
                </td>

                <td>

                    <button
                        class="edit-btn"
                        onclick="openRegistrationEdit(
                            ${registration.registration_id}
                        )"
                    >
                        Edit
                    </button>


                    ${
                        registration.status !== "Cancelled"
                        ?

                        `<button
                            class="cancel-btn"
                            onclick="cancelRegistration(
                                ${registration.registration_id}
                            )"
                        >
                            Cancel
                        </button>`

                        : ""
                    }

                </td>

            </tr>

        `;

    });

}


// =====================================================
// SEARCH PARTICIPANT
// =====================================================

async function searchByParticipant() {

    const name =
        document.getElementById(
            "searchParticipantName"
        ).value.trim();


    if (!name) {

        loadRegistrations();

        return;

    }


    const response =
        await fetch(
            `/registrations/search?participant_name=${encodeURIComponent(name)}`
        );


    const data =
        await response.json();


    displayRegistrations(data);

}


// =====================================================
// SEARCH EVENT
// =====================================================

async function searchByEvent() {

    const name =
        document.getElementById(
            "searchEventName"
        ).value.trim();


    if (!name) {

        loadRegistrations();

        return;

    }


    const response =
        await fetch(
            `/registrations/search?event_name=${encodeURIComponent(name)}`
        );


    const data =
        await response.json();


    displayRegistrations(data);

}


// =====================================================
// CANCEL
// =====================================================

async function cancelRegistration(id) {

    if (!confirm(
        "Cancel this registration?"
    )) {

        return;

    }


    const response =
        await fetch(
            `/registrations/${id}/cancel`,
            {
                method: "PATCH"
            }
        );


    const result =
        await response.json();


    if (!response.ok) {

        showMessage(
            result.detail ||
            "Cancellation failed",
            "error"
        );

        return;

    }


    showMessage(
        "Registration cancelled successfully!"
    );


    loadRegistrations();

}


// =====================================================
// OPEN EDIT
// =====================================================

async function openRegistrationEdit(id) {

    const response =
        await fetch(
            `/registrations/${id}`
        );


    const registration =
        await response.json();


    await loadEditDropdowns();


    document.getElementById(
        "edit_registration_id"
    ).value =
        registration.registration_id;


    document.getElementById(
        "edit_event_id"
    ).value =
        registration.event_id;


    document.getElementById(
        "edit_participant_id"
    ).value =
        registration.participant_id;


    document.getElementById(
        "edit_registration_date"
    ).value =
        registration.registration_date;


    document.getElementById(
        "edit_status"
    ).value =
        registration.status;


    document.getElementById(
        "registrationModal"
    ).style.display = "block";

}


// =====================================================
// EDIT DROPDOWNS
// =====================================================

async function loadEditDropdowns() {

    const eventResponse =
        await fetch("/events/");

    const events =
        await eventResponse.json();


    const eventSelect =
        document.getElementById(
            "edit_event_id"
        );


    eventSelect.innerHTML = "";


    events.forEach(event => {

        eventSelect.innerHTML += `

            <option value="${event.event_id}">

                ${event.event_name}

            </option>

        `;

    });


    const participantResponse =
        await fetch("/participants/");

    const participants =
        await participantResponse.json();


    const participantSelect =
        document.getElementById(
            "edit_participant_id"
        );


    participantSelect.innerHTML = "";


    participants.forEach(participant => {

        participantSelect.innerHTML += `

            <option
                value="${participant.participant_id}"
            >

                ${participant.name}

            </option>

        `;

    });

}


// =====================================================
// CLOSE MODAL
// =====================================================

function closeRegistrationModal() {

    document.getElementById(
        "registrationModal"
    ).style.display = "none";

}


// =====================================================
// UPDATE
// =====================================================

document.getElementById(
    "editRegistrationForm"
).addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        const id =
            document.getElementById(
                "edit_registration_id"
            ).value;


        const data = {

            event_id:
                Number(
                    document.getElementById(
                        "edit_event_id"
                    ).value
                ),

            participant_id:
                Number(
                    document.getElementById(
                        "edit_participant_id"
                    ).value
                ),

            registration_date:
                document.getElementById(
                    "edit_registration_date"
                ).value,

            status:
                document.getElementById(
                    "edit_status"
                ).value

        };


        const response =
            await fetch(
                `/registrations/${id}`,
                {

                    method: "PUT",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body:
                        JSON.stringify(data)

                }
            );


        const result =
            await response.json();


        if (!response.ok) {

            showMessage(
                result.detail ||
                "Update failed",
                "error"
            );

            return;

        }


        showMessage(
            "Registration updated successfully!"
        );


        closeRegistrationModal();

        loadRegistrations();

    }
);


// INITIAL LOAD

loadEventDropdown();

loadParticipantDropdown();

loadRegistrations();


// Set today's date

document.getElementById(
    "registration_date"
).value =
    new Date().toISOString().split("T")[0];