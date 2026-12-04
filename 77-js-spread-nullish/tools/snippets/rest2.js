function receipt(name, ...menus) {
  console.log(`${name}님 주문 ${menus.length}잔`);
  console.log(menus);
}
receipt("하늘", "라떼", "모카", "녹차");
receipt("바다", "아메리카노");
