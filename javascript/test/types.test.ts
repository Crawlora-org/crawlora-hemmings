import { HemmingsClient } from "../src/index.js";

const client = new HemmingsClient({ apiKey: "test-key" });
void client.auction({"auction": "sample"});
void client.request("hemmings-auction", {"auction": "sample"});
const streamResponse: Promise<Response> = client.request("hemmings-auction", {"auction": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("hemmings-auction", {"auction": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.auction({"auction": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("hemmings-auction", {"auction": "sample", "state": "sold"}, { responseType: "text" });
const rawText: Promise<string> = client.request("hemmings-auction", {"auction": "sample"}, { responseType: "text" });
void rawText;


void client.partnerAuctions();
void client.request("hemmings-partner-auctions");
// @ts-expect-error The selected operation requires its documented params.
void client.auction();
