const API_BASE_URL = "http://10.0.0.57:8000";

interface RequestOptions {
	method?: "GET" | "POST" | "PUT" | "DELETE";
	body?: unknown;
	headers?: Record<string, string>;
	urlEncoded?: boolean;
}

export async function api<T>(
	endpoint: string,
	options: RequestOptions = {}
): Promise<T> {
	const { method = "GET", body, headers = {}, urlEncoded = false } = options;

	const response = await fetch(`${API_BASE_URL}${endpoint}`, {
		method,
		headers: {
			Accept: "application/json",
			"Content-Type": urlEncoded
				? "application/x-www-form-urlencoded"
				: "application/json",
			...headers,
		},
		...(body
			? {
					body: urlEncoded
						? new URLSearchParams(body as Record<string, string>)
						: JSON.stringify(body),
			  }
			: {}),
	});

	const data = await response.json();

	if (!response.ok) {
		throw new Error(data.detail || "An error occurred");
	}

	return data;
}

export const authApi = {
	register: (email: string, password: string) =>
		api<{ message: string }>("/user/register", {
			method: "POST",
			body: { email, password },
		}),

	login: (email: string, password: string) =>
		api<{ access_token: string; token_type: string }>("/user/login", {
			method: "POST",
			body: { username: email, password },
			urlEncoded: true,
		}),
};
