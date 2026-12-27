// @ts-check

/**
 * Calculates the sum of the two input arrays.
 *
 * @param {number[]} array1
 * @param {number[]} array2
 * @returns {number} sum of the two arrays
 */
export function twoSum(array1, array2) {
  let one = '';
  let two = '';
  for (let index = 0; index < array1.length; index++) {
    one += array1[index];
  }
  for (let index = 0; index < array2.length; index++) {
    two += array2[index];
  }
  return Number(one) + Number(two);
}

/**
 * Checks whether a number is a palindrome.
 *
 * @param {number} value
 * @returns {boolean} whether the number is a palindrome or not
 */
export function luckyNumber(value) {
  value = String(value);
  
 let num = "";
  for (let index = value.length-1; index > -1; index--) {
    num += String(value[index]);
  }

  if (value == num) {
    return true;
  }
  return false;
}

/**
 * Determines the error message that should be shown to the user
 * for the given input value.
 *
 * @param {string|null|undefined} input
 * @returns {string} error message
 */
export function errorMessage(input) {
  let num = Number(input);
  console.log(num);
  
  if (input == undefined || input == null || input == '') {
    return 'Required field';
  }
  if (isNaN(num) || num == 0 ) {
    return 'Must be a number besides 0';
  }
  return '';
}
