const API_BASE_URL = "http://127.0.0.1:8000/api";

let questions = [];

async function loadQuestions() {
    const token = localStorage.getItem("access_token");
    const examId = localStorage.getItem("selected_exam_id");

    if (!token) {
        window.location.href = "login.html";
        return;
    }

    if (!examId) {
        window.location.href = "exams.html";
        return;
    }

    const questionContainer = document.getElementById("questionContainer");

    try {
        const response = await fetch(`${API_BASE_URL}/exams/${examId}/questions/`, {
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

        questions = await response.json();

        questionContainer.innerHTML = questions.map((q, index) => `
            <div class="card">
                <h3>Q${index + 1}. ${q.question_text}</h3>

                <label class="option">
                    <input type="radio" name="question_${q.id}" value="A"> ${q.option_a}
                </label>

                <label class="option">
                    <input type="radio" name="question_${q.id}" value="B"> ${q.option_b}
                </label>

                <label class="option">
                    <input type="radio" name="question_${q.id}" value="C"> ${q.option_c}
                </label>

                <label class="option">
                    <input type="radio" name="question_${q.id}" value="D"> ${q.option_d}
                </label>
            </div>
        `).join("");

    } catch (error) {
        questionContainer.innerHTML = `<div class="card"><p class="error">Unable to load questions.</p></div>`;
    }
}

async function submitExam() {
    const token = localStorage.getItem("access_token");
    const examId = localStorage.getItem("selected_exam_id");
    const message = document.getElementById("message");

    const answers = questions.map(q => {
        const selectedOption = document.querySelector(`input[name="question_${q.id}"]:checked`);

        return {
            question_id: q.id,
            selected_answer: selectedOption ? selectedOption.value : ""
        };
    });

    try {
        const response = await fetch(`${API_BASE_URL}/exams/${examId}/submit/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify({ answers: answers })
        });

        const data = await response.json();

        if (response.ok) {
            localStorage.setItem("latest_score", data.score);
            localStorage.setItem("total_questions", data.total_questions);
            localStorage.setItem("percentage", data.percentage);

            window.location.href = "result.html";
        } else {
            message.innerHTML = "Unable to submit exam.";
            message.className = "error";
        }

    } catch (error) {
        message.innerHTML = "Server connection failed.";
        message.className = "error";
    }
}

loadQuestions();