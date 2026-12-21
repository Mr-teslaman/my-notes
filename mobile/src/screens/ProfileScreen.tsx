import React, { useEffect, useState } from "react";
import { View, Text, TouchableOpacity, StyleSheet, Alert, ScrollView } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation } from "@react-navigation/native";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";
import { fetchStats } from "../api/notesApi";
import { spacing, radius } from "../theme";

export default function ProfileScreen() {
  const { user, logout } = useAuth();
  const { theme } = useTheme();
  const navigation: any = useNavigation();
  const [stats, setStats] = useState({ total: 0, pinned: 0, favourites: 0, archived: 0 });

  useEffect(() => {
    (async () => {
      try { setStats(await fetchStats()); } catch {}
    })();
  }, []);

  const confirmLogout = () => {
    Alert.alert("Log out", "Are you sure?", [
      { text: "Cancel", style: "cancel" },
      { text: "Log out", style: "destructive", onPress: logout },
    ]);
  };

  const menu = [
    { label: "Dashboard", icon: "🏠", screen: "HomeTab" },
    { label: "All Notes", icon: "📝", screen: "NotesTab" },
    { label: "Favourites", icon: "❤️", screen: "FavouritesTab" },
    { label: "Pinned Notes", icon: "📌", screen: "PinnedTab" },
    { label: "Categories", icon: "🗂️", screen: "CategoriesTab" },
    { label: "Archived Notes", icon: "📦", screen: "ArchivedTab" },
    { label: "Trash", icon: "🗑️", screen: "TrashTab" },
    { label: "📚 Study Notes", icon: "📚", screen: "StudyTab" },
    { label: "Settings", icon: "⚙️", screen: "SettingsTab" },
  ];

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <ScrollView contentContainerStyle={s.container}>
        <View style={s.topCard}>
          <View style={[s.avatar, { backgroundColor: theme.primary }]}>
            <Text style={s.avatarText}>{user?.username?.[0]?.toUpperCase() || "?"}</Text>
          </View>
          <Text style={[s.name, { color: theme.text }]}>{user?.username}</Text>
          <Text style={[s.email, { color: theme.textMuted }]}>{user?.email || "No email"}</Text>

          <View style={[s.statsRow, { borderColor: theme.border }]}>
            <View style={s.statBox}>
              <Text style={[s.statNum, { color: theme.primary }]}>{stats.total}</Text>
              <Text style={[s.statLabel, { color: theme.textMuted }]}>Notes</Text>
            </View>
            <View style={s.statBox}>
              <Text style={[s.statNum, { color: theme.primary }]}>{stats.pinned}</Text>
              <Text style={[s.statLabel, { color: theme.textMuted }]}>Pinned</Text>
            </View>
            <View style={s.statBox}>
              <Text style={[s.statNum, { color: theme.primary }]}>{stats.favourites}</Text>
              <Text style={[s.statLabel, { color: theme.textMuted }]}>Favourites</Text>
            </View>
            <View style={s.statBox}>
              <Text style={[s.statNum, { color: theme.primary }]}>{stats.archived}</Text>
              <Text style={[s.statLabel, { color: theme.textMuted }]}>Archived</Text>
            </View>
          </View>
        </View>

        <Text style={[s.sectionTitle, { color: theme.text }]}>Quick Links</Text>

        {menu.map((m) => (
          <TouchableOpacity
            key={m.screen}
            style={[s.menuItem, { borderBottomColor: theme.border }]}
            onPress={() => navigation.navigate(m.screen)}
          >
            <Text style={s.menuIcon}>{m.icon}</Text>
            <Text style={[s.menuLabel, { color: theme.text }]}>{m.label}</Text>
            <Text style={{ color: theme.textMuted }}>›</Text>
          </TouchableOpacity>
        ))}

        <TouchableOpacity style={[s.logoutBtn, { backgroundColor: theme.danger }]} onPress={confirmLogout}>
          <Text style={s.logoutText}>Log Out</Text>
        </TouchableOpacity>
      </ScrollView>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  container: { padding: spacing.lg, paddingBottom: 100 },
  topCard: { alignItems: "center", paddingVertical: spacing.xl, borderRadius: radius.lg, backgroundColor: "transparent" },
  avatar: { width: 96, height: 96, borderRadius: 48, alignItems: "center", justifyContent: "center", marginBottom: spacing.md },
  avatarText: { color: "#fff", fontSize: 40, fontWeight: "700" },
  name: { fontSize: 22, fontWeight: "700" },
  email: { fontSize: 14, marginTop: spacing.xs },
  statsRow: { flexDirection: "row", width: "100%", justifyContent: "space-around", marginTop: spacing.xl, paddingVertical: spacing.lg, borderTopWidth: 1, borderBottomWidth: 1 },
  statBox: { alignItems: "center" },
  statNum: { fontSize: 20, fontWeight: "700" },
  statLabel: { fontSize: 12, marginTop: 2 },
  sectionTitle: { fontSize: 16, fontWeight: "700", marginTop: spacing.xl, marginBottom: spacing.sm },
  menuItem: { flexDirection: "row", alignItems: "center", paddingVertical: spacing.md, borderBottomWidth: 1 },
  menuIcon: { fontSize: 20, width: 32 },
  menuLabel: { flex: 1, fontSize: 15 },
  logoutBtn: { marginTop: spacing.xl, padding: spacing.md, borderRadius: radius.md, alignItems: "center" },
  logoutText: { color: "#fff", fontWeight: "700", fontSize: 16 },
});