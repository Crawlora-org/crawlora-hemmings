import { HemmingsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HemmingsClient({ apiKey });

  const catalog = await client.catalog({  });
  console.log("catalog", catalog);
  const priceGuideSelectors = await client.priceGuideSelectors({  });
  console.log("priceGuideSelectors", priceGuideSelectors);
