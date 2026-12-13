Let's understand `researchApi.js` line by line in simple Hindi. इस file का काम है **React Frontend और FastAPI Backend के बीच communication करना और SSE events receive करना।**

## **1.&#x20;**`researchApi.js`**&#x20;complete code**

```

const API_URL = import.meta.env.VITE_API_URL;

export const startResearch = async (topic, onEvent) => {
  const response = await fetch(`${API_URL}/api/research/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "text/event-stream",
    },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    throw new Error("Failed to start research");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();

    if (done) break;

    buffer += decoder.decode(value, { stream: true });

    const events = buffer.split("\n\n");

    buffer = events.pop();

    for (const event of events) {
      const dataLine = event
        .split("\n")
        .find((line) => line.startsWith("data:"));

      if (!dataLine) continue;

      const data = JSON.parse(dataLine.replace("data:", "").trim());

      onEvent(data);
    }
  }
};

```

## **2. Line-by-line explanation**

**1. API URL**

```
const API_URL = import.meta.env.VITE_API_URL;
```

- `.env` file से backend URL लेता है।
- इससे URL को बार-बार लिखने की जरूरत नहीं पड़ती।

**2. Function declaration**

```
export const startResearch = async (topic, onEvent) => {
```

- `startResearch` research शुरू करने वाला function है।
- `topic` = User का research topic।
- `onEvent` = Backend से आने वाले events को handle करने वाला callback।
- `async` = इसमें asynchronous operation होगा।

**3. Fetch request**

```
const response = await fetch(`${API_URL}/api/research/stream`, {
```

- `fetch()` Backend को HTTP request भेजता है।
- `await` response आने तक wait करता है।
- URL में `/api/research/stream` हमारा FastAPI endpoint है।

**4. HTTP method**

```
method: "POST",
```

- POST का उपयोग Backend को data भेजने के लिए करते हैं।
- यहाँ हम research topic भेज रहे हैं।

**5. Headers**

```
headers: {
  "Content-Type": "application/json",
  Accept: "text/event-stream",
},
```

- `Content-Type` बताता है कि हम JSON data भेज रहे हैं।
- `Accept` बताता है कि हमें SSE stream response चाहिए।

**6. Request body**

```
body: JSON.stringify({ topic }),
```

- `topic` को JSON string में convert करके Backend को भेजता है।
- Example: `{"topic":"Artificial Intelligence"}`

**7. Response validation**

```
if (!response.ok) {
  throw new Error("Failed to start research");
}
```

- Check करता है कि HTTP response successful है या नहीं।
- अगर success नहीं है तो error throw करता है।

**8. Reader**

```
const reader = response.body.getReader();
```

- Backend से आने वाले stream data को पढ़ने के लिए reader बनाता है।
- यह data को छोटे chunks में receive कर सकता है।

**9. Decoder**

```
const decoder = new TextDecoder();
```

\- Received bytes को readable text में convert करता है।

**10. Buffer**

```
let buffer = "";
```

- Incomplete event data temporarily store करता है।
- क्योंकि SSE event कभी-कभी अलग-अलग chunks में आ सकता है।

**11. While loop**

```
while (true) {
```

\- जब तक stream चल रही है, तब तक data receive करता रहेगा।

**12. Read data**

```
const { done, value } = await reader.read();
```

- `reader.read()` अगला data chunk पढ़ता है।
- `value` = Received data।
- `done` = Stream पूरी हुई या नहीं।

**13. Stop condition**

```
if (done) break;
```

\- अगर stream complete हो गई तो loop बंद कर देता है।

**14. Decode data**

```
buffer += decoder.decode(value, { stream: true });
```

- Bytes को text में convert करता है।
- `stream: true` incomplete characters को अगले chunk तक सही तरीके से handle करता है।
- Decoded text को buffer में जोड़ता है।

**15. Split events**

```
const events = buffer.split("\n\n");
```

- SSE में दो newline (`\n\n`) एक event को दूसरे से अलग करते हैं।
- इसलिए received text को अलग-अलग events में divide करते हैं।

**16. Keep incomplete data**

```
buffer = events.pop();
```

- आखिरी हिस्सा incomplete हो सकता है।
- उसे अगले chunk के लिए buffer में रखता है।

**17. Loop through events**

```
for (const event of events) {
```

\- हर complete event को एक-एक करके process करता है।

**18. Find data line**

```
const dataLine = event
  .split("\n")
  .find((line) => line.startsWith("data:"));
```

- Event की lines अलग करता है।
- जिस line की शुरुआत `data:` से होती है, उसे find करता है।
- SSE में `data:` के अंदर actual message होता है।

**19. Skip empty event**

```
if (!dataLine) continue;
```

\- अगर `data:` line नहीं मिली तो इस event को skip करता है।

**20. Parse JSON**

```
const data = JSON.parse(dataLine.replace("data:", "").trim());
```

- `data:` हटाता है।
- `trim()` extra spaces हटाता है।
- `JSON.parse()` JSON string को JavaScript object में convert करता है।

Example:

```
'{"type":"status","agent":"search","status":"running"}'
```

Convert होकर:

```
{
  type: "status",
  agent: "search",
  status: "running"
}
```

**21. Send event to Home.jsx**

```
onEvent(data);
```

- Received event को `Home.jsx` के callback function तक भेजता है।
- वहाँ agent status, report या error update होता है।

## **3. पूरा flow याद रखो**

1. **Home.jsx**

   User topic देता है और `startResearch()` call करता है।
2. **fetch()**

   Topic को FastAPI तक भेजता है।
3. **reader.read()**

   Backend से streaming data पढ़ता है।
4. **TextDecoder + JSON.parse()**

   Data को readable JavaScript object बनाता है।
5. **onEvent(data)**

   Event वापस Home.jsx को भेजता है।
6. **React State Update**

   UI पर live progress और final report दिखती है।

## **4. Interview के लिए important terms**

| Term       | Simple meaning                         |
| ---------- | -------------------------------------- |
| Fetch      | API request भेजना                      |
| POST       | Backend को data भेजना                  |
| Headers    | Request की information                 |
| Reader     | Stream data पढ़ना                      |
| Decoder    | Bytes को text बनाना                    |
| Buffer     | Incomplete data temporarily रखना       |
| JSON.parse | JSON string को object बनाना            |
| Callback   | एक function को दूसरे function में देना |
| SSE        | Server से live updates receive करना    |

**एक important note:** यह starter code basic SSE format के लिए है, जहाँ हर event एक `data:` line में JSON भेजता है। Production में multiple `data:` lines, stream errors और cancellation भी handle करना चाहिए।