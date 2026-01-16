function togglePassword() {
    const pass = document.getElementById("password");
    pass.type = pass.type === "password" ? "text" : "password";
}

function successAnimation() {
    document.querySelector(".login-card").classList.add("success");
}
