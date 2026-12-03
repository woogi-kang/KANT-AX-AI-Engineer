const menus = ["아메리카노", "라떼", "모카", "녹차"];
const [first, second] = menus;
const [, , third] = menus;
const [head, ...others] = menus;
console.log(first, second, third);
console.log(head, others);
