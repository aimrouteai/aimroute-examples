import OpenAI from 'openai';

const apiKey = process.env.AIMROUTE_API_KEY;
if (!apiKey) {
  throw new Error('Set AIMROUTE_API_KEY first');
}

/** OpenAI SDK client pointed at AimRoute. */
export const client = new OpenAI({ baseURL: 'https://api.aimroute.ai/v1', apiKey });
