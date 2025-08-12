document.addEventListener("DOMContentLoaded", function () {
    const taskList = document.querySelector("ul");

    // Function to show toast notifications
    function showToast(message, type = "default") {
        const toast = document.createElement("div");
        toast.className = `toast ${type}`;
        toast.textContent = message;
        document.body.appendChild(toast);
        setTimeout(() => {
            toast.classList.add("show");
        }, 10);
        setTimeout(() => {
            toast.classList.remove("show");
            setTimeout(() => toast.remove(), 300);
        }, 2000);
    }

    // Confirm and fade-out animation for delete
    taskList.addEventListener("click", function (e) {
        if (e.target && e.target.classList.contains("delete")) {
            e.preventDefault();
            if (confirm("🗑 Are you sure you want to delete this task?")) {
                const li = e.target.closest("li");
                li.classList.add("fade-out");
                setTimeout(() => {
                    window.location.href = e.target.href;
                }, 300);
                showToast("Task deleted ❌", "error");
            }
        }
    });

    // Animation for marking complete
    taskList.addEventListener("click", function (e) {
        if (e.target && e.target.classList.contains("complete")) {
            e.preventDefault();
            const li = e.target.closest("li");
            li.classList.add("task-complete-animate");
            setTimeout(() => {
                window.location.href = e.target.href;
            }, 400);
            showToast("Task completed ✅", "success");
        }
    });

    // Fade-in effect for all tasks when page loads
    document.querySelectorAll("li").forEach((li, idx) => {
        li.style.opacity = 0;
        setTimeout(() => {
            li.style.transition = "opacity 0.4s ease";
            li.style.opacity = 1;
        }, idx * 100);
    });
});
