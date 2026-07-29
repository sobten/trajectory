// Функции авторизации по контракту backend (FastAPI, /api/v1).

import { apiRequest } from './client';

export interface TokenPair {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface CurrentUser {
  id: number;
  email: string;
  name: string;
  role: string;
  timezone: string;
}

export function login(email: string, password: string): Promise<TokenPair> {
  return apiRequest<TokenPair>('/auth/login', {
    method: 'POST',
    body: { email, password },
    skipAuth: true,
  });
}

export function register(email: string, name: string, password: string): Promise<TokenPair> {
  return apiRequest<TokenPair>('/auth/register', {
    method: 'POST',
    body: { email, name, password },
    skipAuth: true,
  });
}

export function refresh(refreshToken: string): Promise<TokenPair> {
  return apiRequest<TokenPair>('/auth/refresh', {
    method: 'POST',
    body: { refresh_token: refreshToken },
    skipAuth: true,
  });
}

export function getMe(): Promise<CurrentUser> {
  return apiRequest<CurrentUser>('/users/me');
}
