const members = [
  { name: "하늘", address: { city: "서울" } },
  { name: "바다" },
  { name: "구름", address: { city: "부산" } },
];
for (const m of members) {
  console.log(m.name, m.address?.city);
}
