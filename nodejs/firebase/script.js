// using the firebase app to initialize the firebase app
import { initializeApp } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-app.js";
import { getDatabase } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-database.js";

// Your web app's Firebase database configuration
const firebaseConfig = {
  databaseURL: "https://extension-be-default-rtdb.europe-west1.firebasedatabase.app/"
};

// Initialize Firebase app and get a reference to the database service
const app = initializeApp(firebaseConfig);
const db = getDatabase(app);

// Get references to DOM elements
const inputEl = document.getElementById("input-el");
const ulEl = document.getElementById("ul-el");
const inputBtn = document.getElementById("input-btn");
const deleteBtn = document.getElementById("delete-btn");


// Render the lead to the user
const render = (leads) => {
  let listItems = "";
  for (const lead of leads) {
    listItems += `<li><a href="${lead}" target="_blank">${lead}</a></li>`;
  }
  ulEl.innerHTML = listItems;
};

// pick the double click, clear local storage, myLeads and Dom
deleteBtn.addEventListener("dblclick", () => {
});

// get the inputs from the leads
inputBtn.addEventListener("click", () => {
  inputEl.value = "";
});
