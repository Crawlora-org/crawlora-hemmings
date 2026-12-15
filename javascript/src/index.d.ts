import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class HemmingsClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auction(params: OperationParamsMap["hemmings-auction"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  partnerAuctions(params?: OperationParamsMap["hemmings-partner-auctions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soldAuctions(params?: OperationParamsMap["hemmings-sold-auctions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalog(params?: OperationParamsMap["hemmings-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clubs(params?: OperationParamsMap["hemmings-clubs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  club(params: OperationParamsMap["hemmings-club"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dealers(params?: OperationParamsMap["hemmings-dealers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dealersByLocation(params: OperationParamsMap["hemmings-dealers-by-location"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dealerShowroom(params?: OperationParamsMap["hemmings-dealer-showroom"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["hemmings-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsFilters(params?: OperationParamsMap["hemmings-events-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["hemmings-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["hemmings-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listing(params: OperationParamsMap["hemmings-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["hemmings-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soldClassifieds(params?: OperationParamsMap["hemmings-sold-classifieds"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  metros(params?: OperationParamsMap["hemmings-metros"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  museums(params?: OperationParamsMap["hemmings-museums"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  museumsFilters(params?: OperationParamsMap["hemmings-museums-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  museum(params: OperationParamsMap["hemmings-museum"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  partsFilters(params?: OperationParamsMap["hemmings-parts-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  part(params: OperationParamsMap["hemmings-part"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  parts(params?: OperationParamsMap["hemmings-parts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuide(params?: OperationParamsMap["hemmings-price-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuideSelectors(params?: OperationParamsMap["hemmings-price-guide-selectors"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auction(params: OperationParamsMap["hemmings-auction"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  partnerAuctions(params?: OperationParamsMap["hemmings-partner-auctions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soldAuctions(params?: OperationParamsMap["hemmings-sold-auctions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalog(params?: OperationParamsMap["hemmings-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clubs(params?: OperationParamsMap["hemmings-clubs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  club(params: OperationParamsMap["hemmings-club"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dealers(params?: OperationParamsMap["hemmings-dealers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dealersByLocation(params: OperationParamsMap["hemmings-dealers-by-location"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dealerShowroom(params?: OperationParamsMap["hemmings-dealer-showroom"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["hemmings-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsFilters(params?: OperationParamsMap["hemmings-events-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["hemmings-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["hemmings-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listing(params: OperationParamsMap["hemmings-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["hemmings-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soldClassifieds(params?: OperationParamsMap["hemmings-sold-classifieds"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  metros(params?: OperationParamsMap["hemmings-metros"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  museums(params?: OperationParamsMap["hemmings-museums"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  museumsFilters(params?: OperationParamsMap["hemmings-museums-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  museum(params: OperationParamsMap["hemmings-museum"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  partsFilters(params?: OperationParamsMap["hemmings-parts-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  part(params: OperationParamsMap["hemmings-part"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  parts(params?: OperationParamsMap["hemmings-parts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuide(params?: OperationParamsMap["hemmings-price-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuideSelectors(params?: OperationParamsMap["hemmings-price-guide-selectors"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  auction(...args: OperationRequestArgs<"hemmings-auction">): Promise<OperationResponseMap["hemmings-auction"]>;
  partnerAuctions(...args: OperationRequestArgs<"hemmings-partner-auctions">): Promise<OperationResponseMap["hemmings-partner-auctions"]>;
  soldAuctions(...args: OperationRequestArgs<"hemmings-sold-auctions">): Promise<OperationResponseMap["hemmings-sold-auctions"]>;
  catalog(...args: OperationRequestArgs<"hemmings-catalog">): Promise<OperationResponseMap["hemmings-catalog"]>;
  clubs(...args: OperationRequestArgs<"hemmings-clubs">): Promise<OperationResponseMap["hemmings-clubs"]>;
  club(...args: OperationRequestArgs<"hemmings-club">): Promise<OperationResponseMap["hemmings-club"]>;
  dealers(...args: OperationRequestArgs<"hemmings-dealers">): Promise<OperationResponseMap["hemmings-dealers"]>;
  dealersByLocation(...args: OperationRequestArgs<"hemmings-dealers-by-location">): Promise<OperationResponseMap["hemmings-dealers-by-location"]>;
  dealerShowroom(...args: OperationRequestArgs<"hemmings-dealer-showroom">): Promise<OperationResponseMap["hemmings-dealer-showroom"]>;
  events(...args: OperationRequestArgs<"hemmings-events">): Promise<OperationResponseMap["hemmings-events"]>;
  eventsFilters(...args: OperationRequestArgs<"hemmings-events-filters">): Promise<OperationResponseMap["hemmings-events-filters"]>;
  event(...args: OperationRequestArgs<"hemmings-event">): Promise<OperationResponseMap["hemmings-event"]>;
  filters(...args: OperationRequestArgs<"hemmings-filters">): Promise<OperationResponseMap["hemmings-filters"]>;
  listing(...args: OperationRequestArgs<"hemmings-listing">): Promise<OperationResponseMap["hemmings-listing"]>;
  search(...args: OperationRequestArgs<"hemmings-search">): Promise<OperationResponseMap["hemmings-search"]>;
  soldClassifieds(...args: OperationRequestArgs<"hemmings-sold-classifieds">): Promise<OperationResponseMap["hemmings-sold-classifieds"]>;
  metros(...args: OperationRequestArgs<"hemmings-metros">): Promise<OperationResponseMap["hemmings-metros"]>;
  museums(...args: OperationRequestArgs<"hemmings-museums">): Promise<OperationResponseMap["hemmings-museums"]>;
  museumsFilters(...args: OperationRequestArgs<"hemmings-museums-filters">): Promise<OperationResponseMap["hemmings-museums-filters"]>;
  museum(...args: OperationRequestArgs<"hemmings-museum">): Promise<OperationResponseMap["hemmings-museum"]>;
  partsFilters(...args: OperationRequestArgs<"hemmings-parts-filters">): Promise<OperationResponseMap["hemmings-parts-filters"]>;
  part(...args: OperationRequestArgs<"hemmings-part">): Promise<OperationResponseMap["hemmings-part"]>;
  parts(...args: OperationRequestArgs<"hemmings-parts">): Promise<OperationResponseMap["hemmings-parts"]>;
  priceGuide(...args: OperationRequestArgs<"hemmings-price-guide">): Promise<OperationResponseMap["hemmings-price-guide"]>;
  priceGuideSelectors(...args: OperationRequestArgs<"hemmings-price-guide-selectors">): Promise<OperationResponseMap["hemmings-price-guide-selectors"]>;
}
export { HemmingsClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default HemmingsClient;
