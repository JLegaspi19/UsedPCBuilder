{/* Add Sign out button when user is logged in */}

export function getToken(): string | null {
	if (typeof window === "undefined") return null;
	return localStorage.getItem("token");
}

export function isAuthenticated(): boolean {
	return !!getToken();
}

export function logout(): void {
	localStorage.removeItem("token");
	window.location.href = "/";
}