const API_URL = import.meta.env.VITE_API_URL;

export async function startResearch(topic, onEvent) {
  const response = await fetch(`${API_URL}/api/research/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "text/event-stream",
    },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    throw new Error(`Research failed: ${response.status}`);
  }

  if (!response.body) {
    throw new Error("Streaming response is not supported.");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  let buffer = "";

  try {
    while (true) {
      const { value, done } = await reader.read();

      if (done) break;

      buffer += decoder.decode(value, { stream: true });

      const events = buffer.split("\n\n");
      buffer = events.pop() || "";

      for (const eventText of events) {
        const dataLine = eventText
          .split("\n")
          .find((line) => line.startsWith("data:"));

        if (!dataLine) continue;

        const jsonData = dataLine.slice(5).trim();

        const event = JSON.parse(jsonData);

        onEvent(event);

        if (event.type === "done" || event.type === "error") {
          return;
        }
      }
    }

    buffer += decoder.decode();

    if (buffer.trim()) {
      const dataLine = buffer
        .split("\n")
        .find((line) => line.startsWith("data:"));

      if (dataLine) {
        onEvent(JSON.parse(dataLine.slice(5).trim()));
      }
    }
  } finally {
    reader.releaseLock();
  }
}
