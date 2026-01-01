// Formatting amounts of money held as integer cents.

export function formatCents(cents, currency = 'EUR') {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  const sign = cents < 0 ? '-' : '';
  const abs = Math.abs(cents);
  const units = Math.floor(abs / 100);
  const rest = String(abs % 100).padStart(2, '0');
  return `${sign}${units}.${rest} ${currency}`;
}

export function sumCents(amounts) {
  return amounts.reduce((total, amount) => total + amount, 0);
}
