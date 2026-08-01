// ================================
// Medicine Voice Reminder
// ================================

// Get reminder data from Flask
const reminderData = document.getElementById("reminder-data");
const reminders = reminderData
    ? JSON.parse(reminderData.textContent)
    : [];

console.log("Reminders:", reminders);

// Store spoken reminders
const spoken = new Set();

// Get a female voice (or first available voice)
function getVoice() {

    const voices = speechSynthesis.getVoices();

    return (
        voices.find(v => v.name.includes("Aria")) ||
        voices.find(v => v.name.includes("Zira")) ||
        voices.find(v => v.name.includes("Samantha")) ||
        voices.find(v => v.name.toLowerCase().includes("female")) ||
        voices[0]
    );
}

// Speak reminder
function speakReminder(medicine, time) {

    speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(
        `It's ${time}. Time to take your ${medicine}.`
    );

    speech.lang = "en-US";
    speech.rate = 1;
    speech.pitch = 1;
    speech.volume = 1;

    const voice = getVoice();

    if (voice) {
        speech.voice = voice;
        console.log("Using voice:", voice.name);
    }

    speechSynthesis.speak(speech);
}

// Check reminders
function checkReminder() {

    const now = new Date();

    const currentTime =
        String(now.getHours()).padStart(2, "0") +
        ":" +
        String(now.getMinutes()).padStart(2, "0");

    reminders.forEach(reminder => {

        const id = reminder.medicine + reminder.time;

        if (
            reminder.time === currentTime &&
            reminder.taken === false &&
            !spoken.has(id)
        ) {

            spoken.add(id);

            console.log("Reminder Triggered");

            speakReminder(
                reminder.medicine,
                reminder.time
            );

        }

    });

}

// Wait until browser loads voices
speechSynthesis.onvoiceschanged = function () {

    console.log("Voices Loaded");

    setInterval(checkReminder, 1000);

};

// Some browsers already have voices loaded
if (speechSynthesis.getVoices().length > 0) {

    setInterval(checkReminder, 1000);

}