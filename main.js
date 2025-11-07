document.getElementById("play-btn").addEventListener("click", () => {
    pyodide.runPythonAsync("play_game()");
});
