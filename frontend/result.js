function loadResult() {
    const score = localStorage.getItem("latest_score");
    const total = localStorage.getItem("total_questions");
    const percentage = localStorage.getItem("percentage");

    document.getElementById("scoreText").innerHTML = `${score} / ${total}`;
    document.getElementById("percentageText").innerHTML = `Percentage: ${percentage}%`;
}

function goToExams() {
    window.location.href = "exams.html";
}

loadResult();