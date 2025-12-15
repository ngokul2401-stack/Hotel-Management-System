function validateBooking() {
let name = document.getElementById("name").value.trim();
let room = document.getElementById("room").value.trim();
let days = document.getElementById("days").value.trim();
let error = document.getElementById("error");


if (name === "" || room === "" || days === "") {
error.innerText = "All fields are required";
return false;
}


if (isNaN(room) || isNaN(days)) {
error.innerText = "Room number and days must be numbers";
return false;
}


if (days <= 0) {
error.innerText = "Days must be greater than 0";
return false;
}


error.innerText = "";
return true;
}