// Login
function login() {
  fetch("/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      email: document.getElementById("email").value,
      password: document.getElementById("password").value
    })
  })
  .then(res => res.json())
  .then(data => {
    if (data.token) {
      localStorage.setItem("token", data.token);
      localStorage.setItem("name", data.name);
      localStorage.setItem("role", data.role);
      window.location.href = "/dashboard";
    } else {
      document.getElementById("error").innerText = data.error;
    }
  });
}


// Register
function register() {
  const name = document.getElementById("name").value;
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  // Validation
  if (!name || !email || !password) {
    document.getElementById("msg").innerText = "All fields required";
    return;
  }

  if (!email.includes("@")) {
    document.getElementById("msg").innerText = "Enter valid email";
    return;
  }

  if (password.length < 6) {
    document.getElementById("msg").innerText = "Password must be at least 6 characters";
    return;
  }

  // Api Call
  fetch("/register", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      name: name,
      email: email,
      password: password
    })
  })
  .then(res => {
  if (!res.ok) throw new Error("Request failed");
  return res.json();
})
  .then(data => {
    if (data.message) {
      document.getElementById("msg").innerText = data.message;
      document.getElementById("msg").style.color = "green";

      setTimeout(() => {
        window.location.href = "/";
      }, 1500);
    } else {
      document.getElementById("msg").innerText = data.error;
      document.getElementById("msg").style.color = "red";
    }
  });
}


// Load Favourites
function loadFavourites() {
  fetch("/favourites", {
    headers: {
      "Authorization": "Bearer " + localStorage.getItem("token")
    }
  })
  .then(res => res.json())
  .then(data => {
    let list = document.getElementById("list");
    list.innerHTML = "";

    if (data.length === 0) {
      list.innerHTML = "<p>No favourites yet</p>";
    }

    data.forEach(item => {
      list.innerHTML += `
        <li>
          ${item.property_name}
          <button onclick="deleteFav(${item.id})">Remove</button>
        </li>
      `;
    });
  });
}


// Add Favourite
function addFav() {
  let name = document.getElementById("prop").value;

  if (!name) {
    alert("Enter property name");
    return;
  }

  fetch("/favourites", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + localStorage.getItem("token")
    },
    body: JSON.stringify({
      property_name: name
    })
  })
  .then(res => res.json())
  .then(() => {
    document.getElementById("prop").value = "";
    alert("Added successfully");
    loadFavourites();
  });
}


// Delete Favourite
function deleteFav(id) {
  fetch("/favourites/" + id, {
    method: "DELETE",
    headers: {
      "Authorization": "Bearer " + localStorage.getItem("token")
    }
  })
  .then(() => loadFavourites());
}


// Logout
function logout() {
  localStorage.clear();
  window.location.href = "/";
}