let myLeads = [];

const inputEl = document.getElementById("input-el");
const ulEl = document.getElementById("ul-el");
const inputBtn = document.getElementById("input-btn");
const tabBtn = document.getElementById("tab-btn");
const deleteBtn = document.getElementById("delete-btn");

// create localStorage and check the truthy value
const leadsFromLocalStorage = JSON.parse(localStorage.getItem("myLeads"))
if (leadsFromLocalStorage) {
  myLeads = leadsFromLocalStorage;
  render(myLeads)
}

tabBtn.addEventListener("click", () => {
  chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {
      myLeads.push(tabs[0].url);
      localStorage.setItem("myLeads", JSON.stringify(myLeads));
      render(myLeads);
  })
})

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
  localStorage.clear()
  myLeads = []
  render(myLeads)
})

// get the inputs from the leads
inputBtn.addEventListener("click", () => {
  myLeads.push(inputEl.value);
  inputEl.value = "";
  localStorage.setItem("myLeads", JSON.stringify(myLeads))
  render(myLeads);
});




// const neebs = async () => {
//   try {
//     const response = await fetch('https://api.writejs.com/dog.ceo/api/breeds/image/random')
//     const data = await response.json()
//   } catch (err) {
//     console.log(err)
//   } finally {
//     console.log('The operation completed!')
//   }
// }

// // Call the function
// neebs()