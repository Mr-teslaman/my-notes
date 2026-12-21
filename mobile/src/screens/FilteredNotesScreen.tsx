import React, { useState, useCallback } from "react";
import { View, Text, FlatList, StyleSheet, TouchableOpacity, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchNotes, toggleTrash, toggleFavourite, toggleArchive, deleteNote, Note } from "../api/notesApi";
import NoteCard from "../components/NoteCard";
import { useTheme } from "../context/ThemeContext";
import { colors, radius, spacing } from "../theme";

export default function FilteredNotesScreen({ mode }: { mode: "pinned" | "favourite" | "archived" | "trash" }) {
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const [notes, setNotes] = useState<Note[]>([]);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async () => {
    try {
      const params: any = {};
      if (mode === "pinned") params.pinned = "true";
      if (mode === "favourite") params.favourite = "true";
      if (mode === "archived") params.archived = "true";
      if (mode === "trash") params.trash = "true";
      const data = await fetchNotes(params);
      setNotes(data);
    } catch (e: any) {
      console.log("Filter notes error:", e?.message);
    } finally {
      setRefreshing(false);
    }
  }, [mode]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const restore = async (note: Note) => { await toggleTrash(note.id); load(); };
  const fav = async (note: Note) => { await toggleFavourite(note.id); load(); };
  const arch = async (note: Note) => { await toggleArchive(note.id); load(); };
  const permanentDelete = (note: Note) => {
    Alert.alert("Delete forever", "This cannot be undone.", [
      { text: "Cancel", style: "cancel" },
      { text: "Delete", style: "destructive", onPress: async () => { await deleteNote(note.id); load(); } },
    ]);
  };

  const titles: any = { pinned: "Pinned Notes", favourite: "Favourites", archived: "Archived Notes", trash: "Trash" };

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <Text style={[s.title, { color: theme.text }]}>{titles[mode]}</Text>
      <FlatList
        data={notes}
        keyExtractor={(item) => String(item.id)}
        contentContainerStyle={s.list}
        onRefresh={() => { setRefreshing(true); load(); }}
        refreshing={refreshing}
        renderItem={({ item }) => (
          <View>
            <NoteCard note={item} onPress={() => mode !== "trash" && navigation.navigate("NotesTab", { screen: "NoteEditor", params: { note: item } })} />
            {mode === "trash" && (
              <View style={s.actions}>
                <TouchableOpacity style={s.actionBtn} onPress={() => restore(item)}><Text style={{ color: theme.primary }}>Restore</Text></TouchableOpacity>
                <TouchableOpacity style={s.actionBtn} onPress={() => permanentDelete(item)}><Text style={{ color: theme.danger }}>Delete Forever</Text></TouchableOpacity>
              </View>
            )}
            {mode === "favourite" && (
              <View style={s.actions}>
                <TouchableOpacity style={s.actionBtn} onPress={() => fav(item)}><Text style={{ color: theme.danger }}>Remove Favourite</Text></TouchableOpacity>
              </View>
            )}
            {mode === "archived" && (
              <View style={s.actions}>
                <TouchableOpacity style={s.actionBtn} onPress={() => arch(item)}><Text style={{ color: theme.primary }}>Unarchive</Text></TouchableOpacity>
              </View>
            )}
          </View>
        )}
        ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>Nothing here yet.</Text>}
      />
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  title: { fontSize: 20, fontWeight: "700", padding: spacing.lg, paddingBottom: 0 },
  list: { paddingHorizontal: spacing.lg, paddingTop: spacing.md, paddingBottom: 100 },
  empty: { textAlign: "center", marginTop: 40 },
  actions: { flexDirection: "row", justifyContent: "space-around", marginBottom: spacing.md },
  actionBtn: { padding: spacing.sm },
});