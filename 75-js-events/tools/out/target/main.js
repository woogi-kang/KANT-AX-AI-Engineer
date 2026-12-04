const buttons = document.querySelectorAll(".menu");
const picked = document.querySelector("#picked");

for (const button of buttons) {
  button.addEventListener("click", (event) => {
    picked.textContent = `고른 메뉴: ${event.target.textContent}`;
    console.log(event.target.textContent);
  });
}
