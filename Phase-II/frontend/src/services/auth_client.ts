"use client";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/v1";

interface UserInfo {
  email?: string;
  name?: string;
  full_name?: string;
  id?: string;
}

export class AuthClient {
  private static STORAGE_KEY = "todo_token";
  private static USER_KEY = "todo_user";

  static async login(data: any) {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    if (!response.ok) throw new Error("Login failed");
    const result = await response.json();
    this.setToken(result.access_token);

    // Try to get user info from response or decode from token
    if (result.user) {
      this.setUser(result.user);
    }

    return result.access_token;
  }

  static async signup(data: any) {
    const response = await fetch(`${API_URL}/auth/signup`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || "Signup failed");
    }
    const result = await response.json();
    this.setToken(result.access_token);

    // Try to get user info from response
    if (result.user) {
      this.setUser(result.user);
    }

    return result.access_token;
  }

  static logout() {
    localStorage.removeItem(this.STORAGE_KEY);
    localStorage.removeItem(this.USER_KEY);
    window.location.href = "/";
  }

  static getToken() {
    if (typeof window === "undefined") return null;
    return localStorage.getItem(this.STORAGE_KEY);
  }

  private static setToken(token: string) {
    localStorage.setItem(this.STORAGE_KEY, token);
  }

  static setUser(user: UserInfo) {
    localStorage.setItem(this.USER_KEY, JSON.stringify(user));
  }

  static getUser(): UserInfo | null {
    if (typeof window === "undefined") return null;
    const userStr = localStorage.getItem(this.USER_KEY);
    if (!userStr) return null;
    try {
      return JSON.parse(userStr);
    } catch {
      return null;
    }
  }

  static isAuthenticated() {
    return !!this.getToken();
  }
}
