export type Profile = { id: string; email: string; locale: string };
export async function api<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch("/api/v1" + path, {
    ...options, credentials: "same-origin",
    headers: { "Content-Type": "application/json", ...options.headers }
  });
  if (!response.ok) throw new Error("request_failed");
  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}
