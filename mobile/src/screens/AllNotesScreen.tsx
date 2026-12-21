import React, { useState, useCallback } from "react";
import { View, Text, TextInput, FlatList, StyleSheet, TouchableOpacity, RefreshControl, ActivityIndicator, Alert, ScrollView } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchNotes, toggleTrash, toggleFavourite, togglePin, toggleArchive, Note } from "../api/notesApi";
import NoteCard from "../components/NoteCard";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function AllNotesScreen({ route }: any) {
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const [notes, setNotes] = useState<Note[]>([]);
  const [search, setSearch] = useState(route?.params?.q || "");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async (q?: string) => {
    try {
      const params: any = {};
      if (q) params.q = q;
      setNotes(await fetchNotes(params));
    } catch (e: any) { Alert.alert("Error", e?.message || "Try again"); }
    finally { setLoading(false); setRefreshing(false); }
  }, []);

  useFocusEffect(useCallback(() => { load(search); }, [load, search]));

  const onTrash = (note: Note) => {
    Alert.alert("Move to Trash", `Move "${note.title || "Untitled"}" to trash?`, [
      { text: "Cancel", style: "cancel" },
      { text: "Trash", style: "destructive", onPress: async () => { await toggleTrash(note.id); load(search); } },
    ]);
  };

  const tabs = [
    { label: "Notes", screen: "NotesTab" },
    { label: "Favourites", screen: "FavouritesTab" },
    { label: "Pinned", screen: "PinnedTab" },
    { label: "Categories", screen: "CategoriesTab" },
    { label: "Archived", screen: "ArchivedTab" },
    { label: "Trash", screen: "TrashTab" },
  ];

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <View style={s.chipsRow}>
        <ScrollView horizontal showsHorizontalScrollIndicator={false}>
          {tabs.map((t) => (
            <TouchableOpacity
              key={t.screen}
              style={[s.chip, { borderColor: theme.border, backgroundColor: theme.surface }]}
              onPress={() => navigation.navigate(t.screen)}
            >
              <Text style={{ color: theme.text }}>{t.label}</Text>
            </TouchableOpacity>
          ))}
        </ScrollView>
      </View>

      <View style={s.topBar}>
        <TextInput
          style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
          placeholder="Search notes, topics, subjects..."
          placeholderTextColor={theme.textMuted}
          value={search}
          onChangeText={setSearch}
          onSubmitEditing={() => {
            if (!search.trim()) return load();
            navigation.navigate("GlobalSearch", { q: search });
          }}
          returnKeyType="search"
        />
      </View>

      {loading ? (
        <ActivityIndicator style={{ marginTop: 40 }} color={theme.primary} />
      ) : (
        <FlatList
          data={notes}
          keyExtractor={(item) => String(item.id)}
          contentContainerStyle={s.list}
          refreshControl={<RefreshControl refreshing={refreshing} onRefresh={() => { setRefreshing(true); load(search); }} colors={[theme.primary]} />}
          renderItem={({ item }) => (
            <View>
              <TouchableOpacity onLongPress={() => onTrash(item)} onPress={() => navigation.navigate("NoteEditor", { note: item })}>
                <NoteCard note={item} />
              </TouchableOpacity>
              <View style={s.actions}>
                <TouchableOpacity onPress={async () => { await toggleFavourite(item.id); load(search); }}><Text style={[s.actionText, { color: theme.primary }]}>❤️ {item.is_favourite ? "Unfav" : "Fav"}</Text></TouchableOpacity>
                <TouchableOpacity onPress={async () => { await togglePin(item.id); load(search); }}><Text style={[s.actionText, { color: theme.primary }]}>📌 {item.is_pinned ? "Unpin" : "Pin"}</Text></TouchableOpacity>
                <TouchableOpacity onPress={async () => { await toggleArchive(item.id); load(search); }}><Text style={[s.actionText, { color: theme.primary }]}>📦 {item.is_archived ? "Unarchive" : "Archive"}</Text></TouchableOpacity>
                <TouchableOpacity onPress={() => onTrash(item)}><Text style={[s.actionText, { color: theme.danger }]}>🗑️</Text></TouchableOpacity>
              </View>
            </View>
          )}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No personal notes found. Use search above for study notes.</Text>}
        />
      )}

      <TouchableOpacity style={[s.fab, { backgroundColor: theme.primary }]} onPress={() => navigation.navigate("NoteEditor")}>
        <Text style={s.fabText}>＋</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  chipsRow: { paddingVertical: spacing.sm, paddingHorizontal: spacing.md },
  chip: { paddingHorizontal: spacing.md, paddingVertical: spacing.sm, borderWidth: 1, borderRadius: radius.md, marginRight: spacing.sm },
  topBar: { paddingHorizontal: spacing.lg, paddingTop: spacing.sm },
  search: { borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingTop: spacing.md, paddingBottom: 100 },
  empty: { textAlign: "center", marginTop: 40 },
  actions: { flexDirection: "row", justifyContent: "space-around", marginBottom: spacing.md },
  actionText: { fontSize: 12, fontWeight: "600" },
  fab: { position: "absolute", right: spacing.lg, bottom: spacing.xl, width: 56, height: 56, borderRadius: 28, alignItems: "center", justifyContent: "center", elevation: 4 },
  fabText: { color: "#fff", fontSize: 28, fontWeight: "700", lineHeight: 32 },
});