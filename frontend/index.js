const ws = new WebSocket("ws://127.0.0.1:8000/ws/gesture");

ws.onmessage = function(event) {
    document.getElementById("video").src =
        "data:image/jpeg;base64," + event.data;
};

function start() {
    fetch("http://127.0.0.1:8000/api/start", {
        method: "POST"
    });
}

function stop() {
    fetch("http://127.0.0.1:8000/api/stop", {
        method: "POST"
    });
}
