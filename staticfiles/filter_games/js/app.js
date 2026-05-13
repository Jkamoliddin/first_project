const minRange = document.getElementById('minRange');
const maxRange = document.getElementById('maxRange');
const minValue = document.getElementById('minValue');
const maxValue = document.getElementById('maxValue');

function updateValues() {
  let min = parseFloat(minRange.value);
  let max = parseFloat(maxRange.value);
  
  if (min > max) {
    [min, max] = [max, min];
  }

  minValue.textContent = min;
  maxValue.textContent = max;
}

minRange.addEventListener('input', updateValues);
maxRange.addEventListener('input', updateValues);
updateValues();