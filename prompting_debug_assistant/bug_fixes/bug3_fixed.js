// Sum the prices that arrive as strings from a form.
function cartTotal(prices) {
  let total = 0;
  for (let i = 0; i < prices.length; i++) {
    total += Number(prices[i]);
  }
  return total;
}

const prices = ["10", "25", "7"];
console.log(cartTotal(prices));
module.exports = cartTotal;
