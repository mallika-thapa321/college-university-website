function validateForm() {
  let email = document.getElementById("email").value;
  if (!email.includes("@")) {
    alert("Invalid Email");
    return false;
  }
}
