let socket;

async function start() {
    sendSettings();

    await fetch("http://127.0.0.1:8000/api/start", { method: "POST" });

    socket = new WebSocket("ws://127.0.0.1:8000/ws/gesture");

    socket.onmessage = function (event) {
        const data = JSON.parse(event.data);

        document.getElementById("video").src =
            "data:image/jpeg;base64," + data.frame;

        document.getElementById("hand-status").innerText =
            "• " + formatHandState(data.hand_state);

        document.getElementById("mode-status").innerText =
            "• " + formatMode(data.mode);

        updateSystemStatus(data.system_state);
    };

    socket.onclose = function () {
        document.getElementById("hand-status").innerText =
            "• Chưa nhận diện tay";

        document.getElementById("mode-status").innerText =
            "• Nghỉ";
    };
}

function stop() {
    fetch("http://127.0.0.1:8000/api/stop", { method: "POST" });

    if (socket) {
        socket.close();
    }
}

// Toggle bảng cài đặt
const toggleBtn = document.getElementById('settings-toggle');
const panel = document.getElementById('settings-panel');

toggleBtn.addEventListener('click', () => {
    panel.style.display = (panel.style.display === 'none' || panel.style.display === '') ? 'block' : 'none';
});

// Test button click (giữ nguyên)
const btn = document.getElementById("clickBtn");
const text = document.getElementById("btnText");

let clickTimeout = null;
let isDoubleClick = false;

function resetAfter(delay = 1500) {
    setTimeout(() => {
        btn.classList.remove("left-click", "right-click", "double-click");
        text.innerText = "Click me!";
        isDoubleClick = false;
    }, delay);
}

function formatHandState(state) {
    switch (state) {
        case "right":
            return "Tay phải";
        case "left":
            return "Tay trái";
        case "both":
            return "Hai tay";
        case "none":
            return "Không phát hiện";
        default:
            return state;
    }
}

function formatMode(mode) {
    switch (mode) {
        case "sleep":
            return "Nghỉ";
        case "drag":
            return "Kéo và thả";
        case "scroll":
            return "Cuộn";
        case "click":
            return "Di chuyển và click";
        default:
            return "Nghỉ";
    }
}

// Xử lý slider + bubble + gửi settings
document.addEventListener('DOMContentLoaded', () => {
    const rangeInputs = document.querySelectorAll('input[type="range"]');

    let debounceTimer;

    rangeInputs.forEach(input => {
        const bubble = input.nextElementSibling; // <output class="range-bubble">

        if (!bubble || !bubble.classList.contains('range-bubble')) return;

        const updateBubble = () => {
            const val = parseFloat(input.value);
            bubble.textContent = Number.isInteger(val) ? val : val.toFixed(2);

            const min = parseFloat(input.min);
            const max = parseFloat(input.max);
            const percent = ((val - min) / (max - min)) * 100;

            // Điều chỉnh vị trí bubble (bù offset để nằm giữa thumb)
            const offset = (percent * 0.15) - 8; // điều chỉnh nhẹ nếu lệch
            bubble.style.left = `calc(${percent}% + ${offset}px)`;

            bubble.classList.add('visible');
        };

        // Khi kéo slider → cập nhật bubble + lên lịch gửi settings
        input.addEventListener('input', () => {
            updateBubble();

            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(sendSettings, 500); // debounce 500ms
        });

        // Hover → hiện bubble
        input.addEventListener('pointerover', () => bubble.classList.add('visible'));

        // Rời chuột → ẩn nếu không đang kéo
        input.addEventListener('pointerout', () => {
            if (!input.matches(':active')) {
                bubble.classList.remove('visible');
            }
        });

        // Khởi tạo ban đầu
        updateBubble();
    });

    // Hàm gửi settings lên backend
    //    function sendSettings() {
    //        const settings = {
    //            sensitivity: parseFloat(document.querySelector('input[aria-label="Độ nhạy"]')?.value || 4.0),
    //            smoothing: parseFloat(document.querySelector('input[aria-label="Làm mượt"]')?.value || 0.2),
    //            touch_threshold: parseFloat(document.querySelector('input[aria-label="Ngưỡng chạm"]')?.value || 0.05),
    //            // Nếu sau này thêm slider khác, thêm vào đây
    //            // click_threshold: ...,
    //            // double_click_threshold: ...,
    //            // cursor_scale: ...
    //        };
    //
    //        fetch("http://127.0.0.1:8000/api/settings", {
    //            method: "POST",
    //            headers: { "Content-Type": "application/json" },
    //            body: JSON.stringify(settings)
    //        })
    //        .then(res => {
    //            if (!res.ok) throw new Error("Lỗi khi cập nhật settings");
    //            return res.json();
    //        })
    //        .then(data => {
    //            console.log("Settings đã cập nhật:", data);
    //        })
    //        .catch(err => {
    //            console.error("Lỗi gửi settings:", err);
    //        });
    //    }
});

function sendSettings() {
    const settings = {
        sensitivity: parseFloat(document.querySelector('input[aria-label="Độ nhạy"]')?.value || 4.0),
        smoothing: parseFloat(document.querySelector('input[aria-label="Làm mượt"]')?.value || 0.2),
        //        touch_threshold: parseFloat(document.querySelector('input[aria-label="Ngưỡng chạm"]')?.value || 0.05),
    };

    fetch("http://127.0.0.1:8000/api/settings", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(settings)
    })
        .then(res => {
            if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
            return res.json();
        })
        .then(data => {
            console.log("Settings cập nhật thành công:", data);
        })
        .catch(err => {
            console.error("Lỗi khi gửi settings:", err);
        });
}

function updateSystemStatus(state) {
    const el = document.getElementById("system-status");

    if (state === "active") {
        el.innerHTML = "<strong>Đang hoạt động</strong>";
        el.classList.remove("inactive");
        el.classList.add("active");
    } else {
        el.innerHTML = "<strong>Chưa hoạt động</strong>";
        el.classList.remove("active");
        el.classList.add("inactive");
    }
}

// CLICK TRÁI
btn.addEventListener("click", function () {
    // playClickSound()
    if (isDoubleClick) return;
    clearTimeout(clickTimeout);
    clickTimeout = setTimeout(() => {
        if (isDoubleClick) return;

        btn.classList.remove("right-click", "double-click");
        btn.classList.add("left-click");
        text.innerText = "Left Click";
        resetAfter();
    }, 300);

});

// DOUBLE CLICK
btn.addEventListener("dblclick", function () {
    // playClickSound()
    isDoubleClick = true;
    clearTimeout(clickTimeout);
    btn.classList.remove("left-click", "right-click");
    btn.classList.add("double-click");
    text.innerText = "Double Click";
    resetAfter(2000); // để lâu hơn cho dễ nhìn
});

// CHUỘT PHẢI
btn.addEventListener("contextmenu", function (e) {
    // playClickSound()
    e.preventDefault();
    btn.classList.remove("left-click", "double-click");
    btn.classList.add("right-click");
    text.innerText = "Right Click";
    resetAfter();
});

// Bật tắt menu hướng dẫn
const guideToggle = document.getElementById("guide-toggle");
const guideBox = document.querySelector(".guide-box");

guideToggle.addEventListener("click", function () {
    guideBox.classList.toggle("active");
});

// // ====== ÂM THANH CLICK ======
// let soundEnabled = true;

// const soundToggleBtn = document.getElementById("sound-toggle");

// // Tạo âm thanh click
// const clickSound = new Audio("./sounds/click.mp3");
// // Cần có file click.mp3 trong thư mục này

// Bật / tắt âm
let soundEnabled = true;
const soundToggleBtn = document.getElementById("sound-toggle");

soundToggleBtn.addEventListener("click", async function () {
    soundEnabled = !soundEnabled;

    if (soundEnabled) {
        soundToggleBtn.textContent = "🔊";
    } else {
        soundToggleBtn.textContent = "🔇";
    }

    await fetch(`http://127.0.0.1:8000/api/sound?enabled=${soundEnabled}`, {
        method: "POST"
    });
});

// // Hàm phát âm thanh
// function playClickSound() {
//     if (soundEnabled) {
//         clickSound.currentTime = 0;
//             clickSound.play();
//     }
// }