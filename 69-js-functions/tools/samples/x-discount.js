const noDiscount = (price) => price;
const memberDiscount = (price) => price * 0.9;
const couponDiscount = (price) => price - 2000;

function checkout(price, discount = noDiscount) {
  const pay = discount(price);
  console.log(`${price}원을 ${pay}원으로`);
}

checkout(10000);
checkout(10000, memberDiscount);
checkout(10000, couponDiscount);
