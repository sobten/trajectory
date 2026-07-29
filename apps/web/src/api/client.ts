// Базовый fetch-клиент для REST API (префикс /api/v1).
// Подставляет Authorization: Bearer, при 401 пробует обновить токен
// через refresh и повторяет запрос один раз.

import { clearTokens, getAccessToken, getRefreshToken, saveTokens } from '../auth/tokenStorage';

const BASE_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000';
const API_PREFIX = '/api/v1';

export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

/** Извлекает человекочитаемое сообщение об ошибке из ответа FastAPI. */
async function extractErrorMessage(response: Response): Promise<string> {
  try {
    const body = await response.json();
    if (typeof body?.detail === 'string') return body.detail;
    if (Array.isArray(body?.detail)) {
      // Ошибки валидации FastAPI: [{loc, msg, type}, ...]
      return body.detail.map((e: { msg?: string }) => e.msg ?? 'Ошибка валидации').join('; ');
    }
  } catch {
    // тело не JSON — вернём общее сообщение
  }
  return `Ошибка запроса (HTTP ${response.status})`;
}

let refreshPromise: Promise<boolean> | null = null;

/**
 * Обновляет пару токенов. Параллельные вызовы объединяются в один запрос,
 * чтобы несколько запросов с 401 не устраивали гонку refresh'ей.
 */
async function tryRefreshToken(): Promise<boolean> {
  if (!refreshPromise) {
    refreshPromise = (async () => {
      const refreshToken = getRefreshToken();
      if (!refreshToken) return false;
      try {
        const response = await fetch(`${BASE_URL}${API_PREFIX}/auth/refresh`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ refresh_token: refreshToken }),
        });
        if (!response.ok) return false;
        const data = await response.json();
        saveTokens(data.access_token, data.refresh_token);
        return true;
      } catch {
        return false;
      }
    })().finally(() => {
      refreshPromise = null;
    });
  }
  return refreshPromise;
}

export interface RequestOptions {
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  body?: unknown;
  /** Не подставлять Authorization (для login/register/refresh). */
  skipAuth?: boolean;
}

export async function apiRequest<T>(path: string, options: RequestOptions = {}): Promise<T> {
  const { method = 'GET', body, skipAuth = false } = options;

  const doFetch = () => {
    const headers: Record<string, string> = {};
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    if (!skipAuth) {
      const token = getAccessToken();
      if (token) headers['Authorization'] = `Bearer ${token}`;
    }
    return fetch(`${BASE_URL}${API_PREFIX}${path}`, {
      method,
      headers,
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
  };

  let response = await doFetch();

  // При 401 — одна попытка обновить токен и повторить запрос.
  if (response.status === 401 && !skipAuth) {
    const refreshed = await tryRefreshToken();
    if (refreshed) {
      response = await doFetch();
    } else {
      clearTokens();
    }
  }

  if (!response.ok) {
    throw new ApiError(response.status, await extractErrorMessage(response));
  }

  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}
