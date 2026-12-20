import axios from "axios";
import AsyncStorage from "@react-native-async-storage/async-storage";

// PC LAN IP from Expo (192.168.1.113) + Django port 8000
export const API_URL = "http://192.168.1.113:8081/api";

const api = axios.create({
  baseURL: API_URL,
  timeout: 10000,
});

api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Token ${token}`;
  }
  return config;
});

export default api;