// Initialisation Telegram Mini App
const tg = window.Telegram.WebApp;
tg.expand(); // utilise tout l’écran

// Afficher le nom de l’utilisateur
const user = tg.initDataUnsafe?.user;

document.getElementById("welcome").innerText = user
    ? `Salut ${user.first_name} !`
    : "Bienvenue !";

// Player
document.getElementById("playBtn").addEventListener("click", () => {
    const player = document.getElementById("player");

    // Exemple : un fichier mp3 libre de droits
    player.src = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3";

    player.play();

    tg.HapticFeedback.notificationOccurred("success");
});
