const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type ApiErrorDetail = {
  field?: string;
  message: string;
};

type ApiErrorPayload = {
  error?: {
    code?: string;
    message?: string;
    details?: ApiErrorDetail[];
    request_id?: string;
  };
};

export class ApiError extends Error {
  status: number;
  code: string;
  details: ApiErrorDetail[];
  requestId: string;

  constructor(
    message: string,
    opts: {
      status: number;
      code?: string;
      details?: ApiErrorDetail[];
      requestId?: string;
    },
  ) {
    super(message);
    this.name = "ApiError";
    this.status = opts.status;
    this.code = opts.code ?? "HTTP_ERROR";
    this.details = opts.details ?? [];
    this.requestId = opts.requestId ?? "-";
  }
}

export async function apiFetch<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  const headers = new Headers(init.headers);
  if (init.body && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const res = await fetch(`${API_URL}${path}`, { ...init, headers });
  const data = (await res.json().catch(() => null)) as
    | (T & ApiErrorPayload)
    | null;

  if (!res.ok) {
    const err = data?.error;
    const details = err?.details ?? [];
    const baseMessage = err?.message ?? `Request failed (${res.status})`;
    const detailText = details
      .map((d) => (d.field ? `${d.field}: ${d.message}` : d.message))
      .filter(Boolean)
      .join(", ");
    const message = detailText ? `${baseMessage} (${detailText})` : baseMessage;

    throw new ApiError(message, {
      status: res.status,
      code: err?.code,
      details,
      requestId: err?.request_id,
    });
  }

  return data as T;
}

export type ChatResponse = {
  reply: string;
};

export function sendChatMessage(text: string): Promise<ChatResponse> {
  return apiFetch<ChatResponse>("/api/v1/chat", {
    method: "POST",
    body: JSON.stringify({ text }),
  });
}
