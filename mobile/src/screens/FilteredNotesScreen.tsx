import React, { useState, useCallback } from "react";
import { View, Text, FlatList, StyleSheet, TouchableOpacity, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchNotes, toggleFavourite, toggleArchive, toggleTrash, deleteNote, Note } from "../api/notesApi";
import NoteCard from "../components/NoteCard";
import { colors, spacing } from "../theme";

export default function FilteredNotesScreen({ mode }: { mode: "pinned" | "favourite" | "archived" | "trash" }) {
  const navigation: any = useNavigation();
  const [notes, setNotes] = useState<Note[]>([]);

  const load = useCallback(async () => {
    try {
      const params: any = {};
      if (mode === "pinned") params.pinned = "true";
      if (mode === "favourite") params.favourite = "true";
      if (mode === "archived") params.archived = "true";
      if (mode === "trash") params.trash = "true";
      const data = await fetchNotes(params);
      setNotes(data);
    } catch {}
  }, [mode]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const restore = async (note: Note) => {
    await toggleTrash(note.id);
    load();
  };

  const permanentDelete = (note: Note) => {
    Alert.alert("Delete forever", "This cannot be undone.", [
      { text: "Cancel", style: "cancel" },
      { text: "Delete", style: "destructive", onPress: async () => { await deleteNote(note.id); load(); } },
    ]);
  };

  return (
    <SafeAreaView style={s.safe} edges={["top"]}>
      <Text style={s.title}>{mode.toUpperCase()}</Text>
      <FlatList
        data={notes}
        keyExtractor={(item) => String(item.id)}
        contentContainerStyle={s.list}
        renderItem={({ item }) => (
          <View>
            <NoteCard note={item} onPress={() => mode !== "trash" && navigation.navigate("NoteEditor", { note: item })} />
            {mode === "trash" && (
              <View style={s.actions}>
                <TouchableOpacity style={s.actionBtn} onPress={() => restore(item)}><Text>Restore</Text></TouchableOpacity>
                <TouchableOpacity style={s.actionBtn} onPress={() => permanentDelete(item)}><Text style={{ color: colors.danger }}>Delete Forever</Text></TouchableOpacity>
              </View>
            )}
          </View>
        )}
        ListEmptyComponent={<Text style={s.empty}>Nothing here yet.</Text>}
      />
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.background },
  title: { fontSize: 20, fontWeight: "700", padding: spacing.lg, color: colors.text },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  empty: { textAlign: "center", color: colors.textMuted, marginTop: 40 },
  actions: { flexDirection: "row", justifyContent: "space-around", marginBottom: spacing.md },
  actionBtn: { padding: spacing.sm },
});