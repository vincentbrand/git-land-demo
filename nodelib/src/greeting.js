// Greetings for the demo CLI.

export const DEFAULT_GREETING = 'Hi';

export function greet(name, greeting = DEFAULT_GREETING) {
  const who = String(name).trim() || 'stranger';
  return `${greeting}, ${who}!`;
}
