import { client } from './client.js';

const response = await client.chat.completions.create({
  model: 'openai/gpt-4o-mini',
  messages: [{ role: 'user', content: 'Say hello in one short sentence.' }],
  max_tokens: 30,
});

console.log(response.choices[0]?.message.content);
console.log(`model: ${response.model}  tokens: ${response.usage?.total_tokens}`);
