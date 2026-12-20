import React from "react";
import { View, Text, TouchableOpacity, StyleSheet, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useAuth } from "../context/AuthContext";
import { colors, spacing, radius } from "../theme";

export default function ProfileScreen() {
  const { user, logout } = useAuth();
  return (
    <SafeAreaView style={s.safe}>
      <View style={s.container}>
        <View style={s.avatar}><Text style={s.avatarText}>{user?.username?.[0]?.toUpperCase()}</Text></View>
        <Text style={s.name}>{user?.username}</Text>
        <Text style={s.email}>{user?.email || "No email"}</Text>
        <TouchableOpacity style={s.logoutBtn} onPress={logout}>
          <Text style={s.logoutText}>Log Out</Text>
        </TouchableOpacity>
      </View>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.background },
  container: { flex: 1, alignItems: "center", justifyContent: "center", padding: spacing.xl },
  avatar: { width: 96, height: 96, borderRadius: 48, backgroundColor: colors.primary, alignItems: "center", justifyContent: "center", marginBottom: spacing.lg },
  avatarText: { color: "#fff", fontSize: 40, fontWeight: "700" },
  name: { fontSize: 22, fontWeight: "700", color: colors.text },
  email: { fontSize: 14, color: colors.textMuted, marginTop: spacing.xs },
  logoutBtn: { marginTop: spacing.xl, backgroundColor: colors.danger, paddingVertical: spacing.md, paddingHorizontal: spacing.xl, borderRadius: radius.md },
  logoutText: { color: "#fff", fontWeight: "600" },
});