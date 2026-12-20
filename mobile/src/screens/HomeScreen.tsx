import React from "react";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { useAuth } from "../context/AuthContext";

export default function HomeScreen() {
  const { user, logout } = useAuth();
  return (
    <View style={s.container}>
      <Text style={s.title}>Hello, {user?.username}!</Text>
      <Text style={s.subtitle}>Your notes will appear here soon.</Text>
      <TouchableOpacity style={s.button} onPress={logout}>
        <Text style={s.buttonText}>Log Out</Text>
      </TouchableOpacity>
    </View>
  );
}

const s = StyleSheet.create({
  container: { flex: 1, padding: 24, justifyContent: "center", alignItems: "center" },
  title: { fontSize: 24, fontWeight: "700" },
  subtitle: { color: "#666", marginVertical: 12 },
  button: { backgroundColor: "#dc2626", padding: 12, borderRadius: 8, marginTop: 20 },
  buttonText: { color: "#fff", fontWeight: "600" },
});