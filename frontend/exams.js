const API_BASE_URL = "http://127.0.0.1:8000/api";

async function loadExams() {
    const token = localStorage.getItem("access_token");

    if (!token) {
        window.location.href = "login.html";
        return;
    }

    const examList = document.getElementById("examList");

    try {
        const response = await fetch(`${API_BASE_URL}/exams/`, {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            alert("Session expired. Please login again.");
            localStorage.clear();
            window.location.href = "login.html";
            return;
        }

        const exams = await response.json();

        if (exams.length === 0) {
            examList.innerHTML = `<div class="card"><p>No exams available.</p></div>`;
            return;
        }

        examList.innerHTML = exams.map(exam => `
            <div class="card">
                <h2>${exam.title}</h2>
                <p>${exam.description}</p>
                <p><strong>Duration:</strong> ${exam.duration_minutes} minutes</p>
                <button onclick="startExam(${exam.id})">Start Exam</button>
            </div>
        `).join("");

    } catch (error) {
        examList.innerHTML = `<div class="card"><p class="error">Unable to load exams.</p></div>`;
    }
}

function startExam(examId) {
    localStorage.setItem("selected_exam_id", examId);
    window.location.href = "exam.html";
}

loadExams();