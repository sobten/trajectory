// Контекст авторизации: состояние «вошёл/не вошёл», токены в localStorage,
// вход, регистрация и выход.

import { createContext, useCallback, useContext, useEffect, useState } from 'react';
import type { ReactNode } from 'react';
import * as authApi from '../api/auth';
import type { CurrentUser } from '../api/auth';
import { clearTokens, getAccessToken, saveTokens } from './tokenStorage';

interface AuthContextValue {
  /** Текущий пользователь или null, если не авторизован. */
  user: CurrentUser | null;
  /** true, пока идёт первичная проверка сохранённой сессии. */
  isLoading: boolean;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, name: string, password: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<CurrentUser | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // При старте: если есть сохранённый токен — подтягиваем профиль.
  useEffect(() => {
    if (!getAccessToken()) {
      setIsLoading(false);
      return;
    }
    authApi
      .getMe()
      .then(setUser)
      .catch(() => clearTokens())
      .finally(() => setIsLoading(false));
  }, []);

  const login = useCallback(async (email: string, password: string) => {
    const tokens = await authApi.login(email, password);
    saveTokens(tokens.access_token, tokens.refresh_token);
    setUser(await authApi.getMe());
  }, []);

  const register = useCallback(async (email: string, name: string, password: string) => {
    const tokens = await authApi.register(email, name, password);
    saveTokens(tokens.access_token, tokens.refresh_token);
    setUser(await authApi.getMe());
  }, []);

  const logout = useCallback(() => {
    clearTokens();
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider
      value={{ user, isLoading, isAuthenticated: user !== null, login, register, logout }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth должен использоваться внутри AuthProvider');
  return ctx;
}
