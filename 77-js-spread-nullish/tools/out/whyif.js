const members = [
  { name: "하늘", address: { city: "서울" } },
  { name: "바다" },
  { name: "구름", address: { city: "부산" } },
];
for (const m of members) {
  let city = undefined;
  if (m.address) {
    city = m.address.city;
  }
  console.log(m.name, city);
}
