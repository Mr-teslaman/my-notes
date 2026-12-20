import React, { createContext, useContext, useState, useEffect } from "react";
import AsyncStorage from "@react-native-async-storage/async-storage";
import api from "../api/client";

type User = { id: number; username: string; email: string };
type AuthContextType = {
  user: User | null;
  loading: boolean;
  login: (username: string, password: string) => Promise<void>;
  register: (username: string, email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
};

const AuthContext = createContext<AuthContextType>({} as AuthContextType);

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      const token = await AsyncStorage.getItem("token");
      if (token) {
        try {
          const res = await api.get("/auth/me/");
          setUser(res.data);
        } catch {
          await AsyncStorage.removeItem("token");
        }
      }
      setLoading(false);
    })();
  }, []);

  const persistToken = async (token: any) => {
    if (!token || typeof token !== "string") {
      throw new Error("Server did not return a valid token");
    }
    await AsyncStorage.setItem("token", token);
  };

  const login = async (username: string, password: string) => {
    const res = await api.post("/auth/login/", { username, password });
    if (!res.data?.token || !res.data?.user) {
      throw { response: { data: "Invalid server response" } };
    }
    await persistToken(res.data.token);
    setUser(res.data.user);
  };

  const register = async (username: string, email: string, password: string) => {
    const res = await api.post("/auth/register/", { username, email, password });
    if (!res.data?.token || !res.data?.user) {
      throw { response: { data: "Invalid server response" } };
    }
    await persistToken(res.data.token);
    setUser(res.data.user);
  };

  const logout = async () => {
    try {
      await api.post("/auth/logout/");
    } catch {}
    await AsyncStorage.removeItem("token");
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);