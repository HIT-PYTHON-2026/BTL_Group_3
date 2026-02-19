let socket;

function start() {
    // Gọi API start
    fetch("http://127.0.0.1:8000/api/start", {
        method: "POST"
    });

    // Kết nối WebSocket
    socket = new WebSocket("ws://127.0.0.1:8000/ws/gesture");

    socket.onmessage = function (event) {
        const data = JSON.parse(event.data);

        // Video
        document.getElementById("video").src =
            "data:image/jpeg;base64," + data.frame;

        const rightHand = document.getElementById("right-hand-status");
        const leftHand = document.getElementById("left-hand-status");

        // Tay phải
        if (data.right_hand && data.right_hand !== "") {
            rightHand.innerText = "• Tay phải: " + data.right_hand;
        } else {
            rightHand.innerText = "• Tay phải: ";
        }

        // Tay trái
        if (data.left_hand && data.left_hand !== "") {
            leftHand.innerText = "• Tay trái: " + data.left_hand;
        } else {
            leftHand.innerText = "• Tay trái: ";
        }
    };

}
function stop() {
    fetch("http://127.0.0.1:8000/api/stop", {
        method: "POST"
    });

    if (socket) {
        socket.close();
    }
}


// Toggle hiển thị bảng cài đặt
const toggleBtn = document.getElementById('settings-toggle');
const panel = document.getElementById('settings-panel');

toggleBtn.addEventListener('click', () => {
    if (panel.style.display === 'none' || panel.style.display === '') {
        panel.style.display = 'block';
    } else {
        panel.style.display = 'none';
    }
});




const btn = document.getElementById("clickBtn");
const text = document.getElementById("btnText");

let clickTimeout = null;
let isDoubleClick = false;

function resetAfter(delay = 1500) {
    setTimeout(() => {
        btn.classList.remove("left-click", "right-click", "double-click");
        text.innerText = "Click me";
        isDoubleClick = false;
    }, delay);
}

// CLICK TRÁI
btn.addEventListener("click", function () {

    if (isDoubleClick) return;

    clickTimeout = setTimeout(() => {
        btn.classList.remove("right-click", "double-click");
        btn.classList.add("left-click");
        text.innerText = "Left Click";
        resetAfter();
    }, 250);

});

// DOUBLE CLICK
btn.addEventListener("dblclick", function () {

    isDoubleClick = true;
    clearTimeout(clickTimeout);

    btn.classList.remove("left-click", "right-click");
    btn.classList.add("double-click");
    text.innerText = "Double Click";

    resetAfter(2000); // để lâu hơn cho dễ nhìn
});

// CHUỘT PHẢI
btn.addEventListener("contextmenu", function (e) {
    e.preventDefault();

    btn.classList.remove("left-click", "double-click");
    btn.classList.add("right-click");
    text.innerText = "Right Click";

    resetAfter();
});
