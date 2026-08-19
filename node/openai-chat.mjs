import OpenAI from "openai";

function required(name) {
  const value = process.env[name];
  if (!value || value.startsWith("replace-")) {
    throw new Error(`Set ${name} before running this example`);
  }
  return value;
}

const client = new OpenAI({
  apiKey: required("OPENAI_API_KEY"),
  baseURL: required("OPENAI_BASE_URL"),
  timeout: 60_000,
});

const stream = await client.chat.completions.create({
  model: required("OPENAI_MODEL"),
  messages: [
    { role: "user", content: "Explain API gateways in one sentence." },
  ],
  stream: true,
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}

process.stdout.write("\n");
