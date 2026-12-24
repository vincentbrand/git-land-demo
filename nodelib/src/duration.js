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

export function parseDuration(text) {
  const pattern = /^(?:(\d+)h)?\s*(?:(\d+)m)?\s*(?:(\d+)s)?$/;
  const match = pattern.exec(String(text).trim());
  if (!match || match[0] === '') {
    throw new SyntaxError(`not a duration: ${text}`);
  }
  const [hours, minutes, seconds] = match.slice(1).map((part) => Number(part ?? 0));
  return hours * 3600 + minutes * 60 + seconds;
}
