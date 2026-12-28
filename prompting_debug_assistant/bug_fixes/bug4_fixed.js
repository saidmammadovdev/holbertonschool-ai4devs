// Return only the even numbers of an array.
function evens(numbers) {
  const result = [];
  for (const n of numbers) {
    if (n % 2 === 0) {
      result.push(n);
    }
  }
  return result;
}

console.log(evens([1, 2, 3, 4, 5, 6]));
module.exports = evens;
