import React, { useCallback, useEffect, useState } from "react";
import {
  View, Text, TextInput, ScrollView, StyleSheet, TouchableOpacity,
  ActivityIndicator, RefreshControl,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";
import { fetchNotes, fetchStats, Note } from "../api/notesApi";
import StatCard from "../components/StatCard";
import NoteCard from "../components/NoteCard";
import { radius, spacing } from "../theme";

export default function HomeScreen() {
  const { user } = useAuth();
  const { theme } = useTheme();
  const navigation: any = useNavigation();
  const [stats, setStats] = useState({ total: 0, pinned: 0, favourites: 0, archived: 0 });
  const [notes, setNotes] = useState<Note[]>([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async () => {
    try {
      const [s, n] = await Promise.all([fetchStats(), fetchNotes({ limit: 5 })]);
      setStats(s || { total: 0, pinned: 0, favourites: 0, archived: 0 });
      setNotes(Array.isArray(n) ? n : []);
    } catch (e: any) {
      console.log("Dashboard load error:", e?.message);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const onRefresh = () => { setRefreshing(true); load(); };

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <ScrollView
        contentContainerStyle={s.container}
        refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} colors={[theme.primary]} />}
        keyboardShouldPersistTaps="handled"
      >
        <View style={s.header}>
          <TouchableOpacity onPress={() => navigation.openDrawer?.()}>
            <Text style={[s.menuBtn, { color: theme.text }]}>☰</Text>
          </TouchableOpacity>
          <Text style={[s.logo, { color: theme.primary }]}>📝 My Notes</Text>
          <TouchableOpacity onPress={() => navigation.navigate("ProfileTab")}>
            <View style={[s.avatar, { backgroundColor: theme.primary }]}>
              <Text style={s.avatarText}>{user?.username?.[0]?.toUpperCase() || "?"}</Text>
            </View>
          </TouchableOpacity>
        </View>

        <Text style={[s.welcome, { color: theme.text }]}>Welcome back, {user?.username}!</Text>
        <Text style={[s.subtitle, { color: theme.textMuted }]}>Here's your notes overview</Text>

        <TextInput
          style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
          placeholder="Search notes..."
          placeholderTextColor={theme.textMuted}
          value={search}
          onChangeText={setSearch}
          onSubmitEditing={() =>
  navigation.navigate("NotesTab", { screen: "GlobalSearch", params: { q: search } })
}
        />

        <View style={s.statsRow}>
          <StatCard label="Total" value={stats.total} />
          <StatCard label="Pinned" value={stats.pinned} />
        </View>
        <View style={s.statsRow}>
          <StatCard label="Favourites" value={stats.favourites} />
          <StatCard label="Archived" value={stats.archived} />
        </View>

        {loading ? (
          <ActivityIndicator color={theme.primary} style={{ marginTop: spacing.xl }} />
        ) : (
          <>
            <Text style={[s.section, { color: theme.text }]}>Recent Notes</Text>
            {notes.length === 0 ? (
              <Text style={[s.empty, { color: theme.textMuted }]}>No notes yet. Tap + to create your first note.</Text>
            ) : (
              notes.map((n) => <NoteCard key={n.id} note={n} />)
            )}
          </>
        )}
      </ScrollView>

      <TouchableOpacity
        style={[s.fab, { backgroundColor: theme.primary }]}
        onPress={() => navigation.navigate("NotesTab", { screen: "NoteEditor" })}
        activeOpacity={0.85}
      >
        <Text style={s.fabText}>＋</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  container: { padding: spacing.lg, paddingBottom: 100 },
  header: { flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginBottom: spacing.lg },
  menuBtn: { fontSize: 24 },
  logo: { fontSize: 18, fontWeight: "700" },
  avatar: { width: 36, height: 36, borderRadius: 18, alignItems: "center", justifyContent: "center" },
  avatarText: { color: "#fff", fontWeight: "700" },
  welcome: { fontSize: 22, fontWeight: "700" },
  subtitle: { fontSize: 14, marginBottom: spacing.lg },
  search: { borderWidth: 1, borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.lg },
  statsRow: { flexDirection: "row", marginHorizontal: -spacing.xs, marginBottom: spacing.sm },
  section: { fontSize: 16, fontWeight: "700", marginTop: spacing.lg, marginBottom: spacing.sm },
  empty: { textAlign: "center", marginTop: spacing.lg },
  fab: { position: "absolute", right: spacing.lg, bottom: spacing.xl, width: 56, height: 56, borderRadius: 28, alignItems: "center", justifyContent: "center", elevation: 4 },
  fabText: { color: "#fff", fontSize: 28, fontWeight: "700", lineHeight: 32 },
});