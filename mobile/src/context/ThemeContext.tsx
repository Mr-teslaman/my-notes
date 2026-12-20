import React, { createContext, useContext, useEffect, useState } from "react";
import AsyncStorage from "@react-native-async-storage/async-storage";
import { colors, darkColors } from "../theme";

type ThemeMode = "light" | "dark";
type ThemeCtx = {
  mode: ThemeMode;
  theme: typeof colors;
  toggle: () => void;
};

const Ctx = createContext<ThemeCtx>({ mode: "light", theme: colors, toggle: () => {} });

export const ThemeProvider = ({ children }: { children: React.ReactNode }) => {
  const [mode, setMode] = useState<ThemeMode>("light");

  useEffect(() => {
    (async () => {
      const saved = await AsyncStorage.getItem("themeMode");
      if (saved === "dark" || saved === "light") setMode(saved);
    })();
  }, []);

  const toggle = async () => {
    const next = mode === "light" ? "dark" : "light";
    setMode(next);
    await AsyncStorage.setItem("themeMode", next);
  };

  const theme = mode === "dark" ? darkColors : colors;

  return <Ctx.Provider value={{ mode, theme, toggle }}>{children}</Ctx.Provider>;
};

export const useTheme = () => useContext(Ctx);