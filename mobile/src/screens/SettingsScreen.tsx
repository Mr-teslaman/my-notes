import React from "react";
import { View, Text, TouchableOpacity, StyleSheet, Switch, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useTheme } from "../context/ThemeContext";
import { useAuth } from "../context/AuthContext";
import { spacing, radius } from "../theme";

export default function SettingsScreen() {
  const { mode, theme, toggle } = useTheme();
  const { logout } = useAuth();

  const confirmLogout = () => {
    Alert.alert("Log out", "Are you sure?", [
      { text: "Cancel", style: "cancel" },
      { text: "Log out", style: "destructive", onPress: logout },
    ]);
  };

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <Text style={[s.header, { color: theme.text }]}>Settings</Text>

      <View style={[s.row, { borderBottomColor: theme.border }]}>
        <Text style={[s.label, { color: theme.text }]}>Dark Mode</Text>
        <Switch value={mode === "dark"} onValueChange={toggle} />
      </View>

      <TouchableOpacity
        style={[s.row, { borderBottomColor: theme.border }]}
        onPress={() => Alert.alert("Notifications", "Preferences coming soon.")}
      >
        <Text style={[s.label, { color: theme.text }]}>Notification Preferences</Text>
        <Text style={{ color: theme.textMuted }}>›</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={[s.row, { borderBottomColor: theme.border }]}
        onPress={() => Alert.alert("Account deletion", "Contact support to delete your account.")}
      >
        <Text style={[s.label, { color: theme.danger }]}>Delete Account</Text>
        <Text style={{ color: theme.textMuted }}>›</Text>
      </TouchableOpacity>

      <TouchableOpacity style={s.logoutBtn} onPress={confirmLogout}>
        <Text style={s.logoutText}>Log Out</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, padding: spacing.lg },
  header: { fontSize: 22, fontWeight: "700", marginBottom: spacing.xl },
  row: {
    flexDirection: "row", justifyContent: "space-between", alignItems: "center",
    paddingVertical: spacing.md, borderBottomWidth: 1,
  },
  label: { fontSize: 15 },
  logoutBtn: { marginTop: spacing.xl, backgroundColor: "#dc2626", padding: spacing.md, borderRadius: radius.md, alignItems: "center" },
  logoutText: { color: "#fff", fontWeight: "700" },
});