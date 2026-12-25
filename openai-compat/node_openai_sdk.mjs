// Call Berthe with the official OpenAI Node SDK.
// The Berthe API is OpenAI-compatible: point baseURL at it. Berthe extensions
// (lang, tools, rags) are extra fields of the request body.
//
// Without BERTHE_API_URL and a live key, this falls back to the Berthe SDK preview mode.
//   npm install && node node_openai_sdk.mjs
const url = process.env.BERTHE_API_URL ?? "";
const key = process.env.BERTHE_API_KEY ?? "";
const messages = [{ role: "user", content: "Mbote! Yo nani?" }];

if (!url || !key || key.startsWith("sk-berthe-preview-")) {
  const { Berthe } = await import("berthe");
  console.log("[preview] No live API configured: using the Berthe SDK preview mode.");
  const response = await new Berthe({ mode: "preview" }).chat({ messages, lang: "ln" });
  console.log(response.text);
} else {
  const { default: OpenAI } = await import("openai");
  const client = new OpenAI({ baseURL: url, apiKey: key });
  const completion = await client.chat.completions.create({
    model: "berthe-mikro-1.0-instruct",
    messages,
    lang: "ln", // Berthe extension, ignored by other OpenAI-compatible servers
  });
  console.log(completion.choices[0].message.content);
}
