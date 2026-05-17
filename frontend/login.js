const API_BASE_URL = "http://127.0.0.1:8000/api";

async function loginUser() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;
    const message = document.getElementById("message");

    if (!username || !password) {
        message.innerHTML = "Please enter username and password.";
        message.className = "error";
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/login/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const data = await response.json();

        if (response.ok) {
            localStorage.setItem("access_token", data.access);
            localStorage.setItem("refresh_token", data.refresh);

            message.innerHTML = "Login successful. Redirecting...";
            message.className = "success";

            setTimeout(() => {
                window.location.href = "exams.html";
            }, 800);
        } else {
            message.innerHTML = "Invalid username or password.";
            message.className = "error";
        }
    } catch (error) {
        message.innerHTML = "Unable to connect to server.";
        message.className = "error";
    }
}