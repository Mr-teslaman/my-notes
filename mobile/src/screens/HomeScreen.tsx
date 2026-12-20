import React, { useCallback, useEffect, useState } from "react";
import {
  View, Text, TextInput, ScrollView, StyleSheet, TouchableOpacity,
  ActivityIndicator, RefreshControl, Alert,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation } from "@react-navigation/native";
import { useAuth } from "../context/AuthContext";
import { fetchNotes, fetchStats, Note } from "../api/notesApi";
import StatCard from "../components/StatCard";
import NoteCard from "../components/NoteCard";
import { colors, radius, spacing } from "../theme";

export default function HomeScreen() {
  const { user } = useAuth();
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

  useEffect(() => { load(); }, [load]);

  const onRefresh = () => { setRefreshing(true); load(); };

  return (
    <SafeAreaView style={s.safe} edges={["top"]}>
      <ScrollView
        contentContainerStyle={s.container}
        refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} />}
        keyboardShouldPersistTaps="handled"
      >
        <View style={s.header}>
          <TouchableOpacity onPress={() => navigation.openDrawer?.()}>
            <Text style={s.menuBtn}>☰</Text>
          </TouchableOpacity>
          <Text style={s.logo}>📝 My Notes</Text>
          <TouchableOpacity onPress={() => navigation.navigate("Profile")}>
            <View style={s.avatar}>
              <Text style={s.avatarText}>{user?.username?.[0]?.toUpperCase() || "?"}</Text>
            </View>
          </TouchableOpacity>
        </View>

        <Text style={s.welcome}>Welcome back, {user?.username}!</Text>
        <Text style={s.subtitle}>Here's your notes overview</Text>

        <TextInput
          style={s.search}
          placeholder="Search notes..."
          value={search}
          onChangeText={setSearch}
          onSubmitEditing={() => navigation.navigate("AllNotes", { q: search })}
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
          <ActivityIndicator color={colors.primary} style={{ marginTop: spacing.xl }} />
        ) : (
          <>
            <Text style={s.section}>Recent Notes</Text>
            {notes.length === 0 ? (
              <Text style={s.empty}>No notes yet. Tap + to create your first note.</Text>
            ) : (
              notes.map((n) => <NoteCard key={n.id} note={n} />)
            )}
          </>
        )}
      </ScrollView>

      <TouchableOpacity
        style={s.fab}
        onPress={() => navigation.navigate("NoteEditor")}
        activeOpacity={0.85}
      >
        <Text style={s.fabText}>＋</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.background },
  container: { padding: spacing.lg, paddingBottom: 100 },
  header: { flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginBottom: spacing.lg },
  menuBtn: { fontSize: 24, color: colors.text },
  logo: { fontSize: 18, fontWeight: "700", color: colors.primary },
  avatar: { width: 36, height: 36, borderRadius: 18, backgroundColor: colors.primary, alignItems: "center", justifyContent: "center" },
  avatarText: { color: "#fff", fontWeight: "700" },
  welcome: { fontSize: 22, fontWeight: "700", color: colors.text },
  subtitle: { fontSize: 14, color: colors.textMuted, marginBottom: spacing.lg },
  search: { borderWidth: 1, borderColor: colors.border, borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.lg },
  statsRow: { flexDirection: "row", marginHorizontal: -spacing.xs, marginBottom: spacing.sm },
  section: { fontSize: 16, fontWeight: "700", color: colors.text, marginTop: spacing.lg, marginBottom: spacing.sm },
  empty: { color: colors.textMuted, textAlign: "center", marginTop: spacing.lg },
  fab: { position: "absolute", right: spacing.lg, bottom: spacing.xl, width: 56, height: 56, borderRadius: 28, backgroundColor: colors.primary, alignItems: "center", justifyContent: "center", elevation: 4 },
  fabText: { color: "#fff", fontSize: 28, fontWeight: "700", lineHeight: 32 },
});