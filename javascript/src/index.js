import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class HemmingsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-hemmings-js/0.1.0" });
    this["auction"] = (...args) => this.request("hemmings-auction", ...args);
    this["partnerAuctions"] = (...args) => this.request("hemmings-partner-auctions", ...args);
    this["soldAuctions"] = (...args) => this.request("hemmings-sold-auctions", ...args);
    this["catalog"] = (...args) => this.request("hemmings-catalog", ...args);
    this["clubs"] = (...args) => this.request("hemmings-clubs", ...args);
    this["club"] = (...args) => this.request("hemmings-club", ...args);
    this["dealers"] = (...args) => this.request("hemmings-dealers", ...args);
    this["dealersByLocation"] = (...args) => this.request("hemmings-dealers-by-location", ...args);
    this["dealerShowroom"] = (...args) => this.request("hemmings-dealer-showroom", ...args);
    this["events"] = (...args) => this.request("hemmings-events", ...args);
    this["eventsFilters"] = (...args) => this.request("hemmings-events-filters", ...args);
    this["event"] = (...args) => this.request("hemmings-event", ...args);
    this["filters"] = (...args) => this.request("hemmings-filters", ...args);
    this["listing"] = (...args) => this.request("hemmings-listing", ...args);
    this["search"] = (...args) => this.request("hemmings-search", ...args);
    this["soldClassifieds"] = (...args) => this.request("hemmings-sold-classifieds", ...args);
    this["metros"] = (...args) => this.request("hemmings-metros", ...args);
    this["museums"] = (...args) => this.request("hemmings-museums", ...args);
    this["museumsFilters"] = (...args) => this.request("hemmings-museums-filters", ...args);
    this["museum"] = (...args) => this.request("hemmings-museum", ...args);
    this["partsFilters"] = (...args) => this.request("hemmings-parts-filters", ...args);
    this["part"] = (...args) => this.request("hemmings-part", ...args);
    this["parts"] = (...args) => this.request("hemmings-parts", ...args);
    this["priceGuide"] = (...args) => this.request("hemmings-price-guide", ...args);
    this["priceGuideSelectors"] = (...args) => this.request("hemmings-price-guide-selectors", ...args);
  }
}

export { HemmingsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default HemmingsClient;
