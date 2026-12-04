const nickInput = document.querySelector("#nick");
const hello = document.querySelector("#hello");

nickInput.addEventListener("input", () => {
  hello.textContent = `안녕하세요, ${nickInput.value}님`;
  console.log(nickInput.value);
});
