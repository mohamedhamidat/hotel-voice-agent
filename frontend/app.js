
const hotelSelect = document.getElementById("hotel");
const callButton = document.getElementById("call-button");
const status = document.getElementById("status");

let room = null;

callButton.addEventListener("click", async () => {
    // Disconnect if already connected
    if (room) {
        await room.disconnect();
        room = null;

        callButton.textContent = "Call";
        status.textContent = "Disconnected";
        return;
    }

    const hotelId = hotelSelect.value;

    callButton.disabled = true;
    callButton.textContent = "Connecting...";
    status.textContent = "Creating session...";

    try {
        // Create hotel session
        const response = await fetch(
            `http://localhost:8001/sessions?hotel_id=${hotelId}`,
            { method: "POST" }
        );

        if (!response.ok) {
            throw new Error("Failed to create session");
        }

        const session = await response.json();

        // Connect to LiveKit
        room = new LivekitClient.Room();

        room.on(
            LivekitClient.RoomEvent.Disconnected,
            () => {
                room = null;
                callButton.textContent = "Call";
                callButton.disabled = false;
                status.textContent = "Disconnected";
            }
        );

        room.on(
    LivekitClient.RoomEvent.TrackSubscribed,
    (track, publication, participant) => {
        if (track.kind === "audio") {
            const audioElement = track.attach();
            audioElement.autoplay = true;
            document.body.appendChild(audioElement);
        }
    }
);

        await room.connect(session.url, session.token);

        // Enable microphone
        await room.localParticipant.setMicrophoneEnabled(true);

        callButton.textContent = "Hang up";
        const status = document.getElementById("status");
        status.textContent = `Connected to ${room.name}`;

    } catch (error) {
        console.error(error);

        if (room) {
            await room.disconnect();
            room = null;
        }

        status.textContent = error.message;
    } finally {
        callButton.disabled = false;
    }
});
