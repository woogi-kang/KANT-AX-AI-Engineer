const button = document.querySelector("#add");

button.addEventListener("click", (event) => {
  console.log(event);
  console.log(event.type);
  console.log(event.target);
});
