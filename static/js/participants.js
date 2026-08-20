const participantForm =
    document.getElementById("participantForm");

const participantTable =
    document.getElementById("participantTable");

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
// ADD PARTICIPANT
// =====================================================

participantForm.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        const data = {

            name:
                document.getElementById("name").value,

            email:
                document.getElementById("email").value,

            phone:
                document.getElementById("phone").value,

            address:
                document.getElementById("address").value
        };


        try {

            const response =
                await fetch("/participants/", {

                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify(data)

                });


            const result =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    result.detail ||
                    "Failed to add participant"
                );

            }


            showMessage(
                "Participant added successfully!"
            );

            participantForm.reset();

            loadParticipants();

        } catch (error) {

            showMessage(
                error.message,
                "error"
            );

        }

    }
);


// =====================================================
// LOAD
// =====================================================

async function loadParticipants() {

    const response =
        await fetch("/participants/");

    const participants =
        await response.json();

    displayParticipants(participants);

}


// =====================================================
// DISPLAY
// =====================================================

function displayParticipants(participants) {

    participantTable.innerHTML = "";


    if (participants.length === 0) {

        participantTable.innerHTML = `
            <tr>
                <td colspan="6">
                    No participants found
                </td>
            </tr>
        `;

        return;

    }


    participants.forEach(participant => {

        participantTable.innerHTML += `

            <tr>

                <td>
                    ${participant.participant_id}
                </td>

                <td>
                    ${participant.name}
                </td>

                <td>
                    ${participant.email}
                </td>

                <td>
                    ${participant.phone}
                </td>

                <td>
                    ${participant.address || ""}
                </td>

                <td>

                    <button
                        class="edit-btn"
                        onclick="openParticipantEdit(
                            ${participant.participant_id}
                        )"
                    >
                        Edit
                    </button>

                    <button
                        class="delete-btn"
                        onclick="deleteParticipant(
                            ${participant.participant_id}
                        )"
                    >
                        Delete
                    </button>

                </td>

            </tr>

        `;

    });

}


// =====================================================
// SEARCH NAME
// =====================================================

async function searchByName() {

    const name =
        document.getElementById(
            "searchParticipant"
        ).value.trim();


    if (!name) {

        loadParticipants();

        return;

    }


    const response =
        await fetch(
            `/participants/search?name=${encodeURIComponent(name)}`
        );


    const data =
        await response.json();

    displayParticipants(data);

}


// =====================================================
// SEARCH EMAIL
// =====================================================

async function searchByEmail() {

    const email =
        document.getElementById(
            "searchEmail"
        ).value.trim();


    if (!email) {

        loadParticipants();

        return;

    }


    const response =
        await fetch(
            `/participants/search?email=${encodeURIComponent(email)}`
        );


    const data =
        await response.json();

    displayParticipants(data);

}


// =====================================================
// OPEN EDIT
// =====================================================

async function openParticipantEdit(id) {

    const response =
        await fetch(`/participants/${id}`);

    const participant =
        await response.json();


    document.getElementById(
        "edit_participant_id"
    ).value = participant.participant_id;


    document.getElementById(
        "edit_name"
    ).value = participant.name;


    document.getElementById(
        "edit_email"
    ).value = participant.email;


    document.getElementById(
        "edit_phone"
    ).value = participant.phone;


    document.getElementById(
        "edit_address"
    ).value = participant.address || "";


    document.getElementById(
        "editParticipantModal"
    ).style.display = "block";

}


// =====================================================
// CLOSE
// =====================================================

function closeParticipantModal() {

    document.getElementById(
        "editParticipantModal"
    ).style.display = "none";

}


// =====================================================
// UPDATE
// =====================================================

document.getElementById(
    "editParticipantForm"
).addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        const id =
            document.getElementById(
                "edit_participant_id"
            ).value;


        const data = {

            name:
                document.getElementById(
                    "edit_name"
                ).value,

            email:
                document.getElementById(
                    "edit_email"
                ).value,

            phone:
                document.getElementById(
                    "edit_phone"
                ).value,

            address:
                document.getElementById(
                    "edit_address"
                ).value

        };


        const response =
            await fetch(
                `/participants/${id}`,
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
            "Participant updated successfully!"
        );


        closeParticipantModal();

        loadParticipants();

    }
);


// =====================================================
// DELETE
// =====================================================

async function deleteParticipant(id) {

    if (!confirm(
        "Are you sure you want to delete this participant?"
    )) {

        return;

    }


    const response =
        await fetch(
            `/participants/${id}`,
            {
                method: "DELETE"
            }
        );


    const result =
        await response.json();


    if (!response.ok) {

        showMessage(
            result.detail ||
            "Delete failed",
            "error"
        );

        return;

    }


    showMessage(
        "Participant deleted successfully!"
    );


    loadParticipants();

}


loadParticipants();