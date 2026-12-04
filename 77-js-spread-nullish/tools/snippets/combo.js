const members = [
  { name: "하늘", address: { city: "서울" } },
  { name: "바다" },
  { name: "구름", address: {} },
];
for (const m of members) {
  const city = m.address?.city ?? "주소 미등록";
  console.log(m.name, city);
}
