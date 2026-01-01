// Human-readable durations.

const UNITS = [
  ['h', 3600],
  ['m', 60],
  ['s', 1],
];

export function formatDuration(totalSeconds) {
  if (!Number.isInteger(totalSeconds) || totalSeconds < 0) {
    throw new RangeError('totalSeconds must be a non-negative integer');
  }
  const parts = [];
  let rest = totalSeconds;
  for (const [label, size] of UNITS) {
    const count = Math.floor(rest / size);
    rest -= count * size;
    if (count > 0) parts.push(`${count}${label}`);
  }
  return parts.length > 0 ? parts.join(' ') : '0s';
}
