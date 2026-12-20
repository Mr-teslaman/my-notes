import axios from "axios";
import AsyncStorage from "@react-native-async-storage/async-storage";

// IMPORTANT: For Expo Go on physical phone, replace with your PC LAN IP
// e.g. http://192.168.1.113:8000/api
export const API_URL = "http://192.168.1.113:8000/api";

const api = axios.create({ baseURL: API_URL });

api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Token ${token}`;
  }
  return config;
});

export default api;