import React, { useState, useCallback } from "react";
import { View, Text, TextInput, FlatList, StyleSheet, TouchableOpacity, RefreshControl, ActivityIndicator, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchNotes, toggleTrash, Note } from "../api/notesApi";
import NoteCard from "../components/NoteCard";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function AllNotesScreen() {
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const [notes, setNotes] = useState<Note[]>([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async (q?: string) => {
    try {
      const params: any = {};
      if (q) params.q = q;
      setNotes(await fetchNotes(params));
    } catch (e: any) {
      Alert.alert("Error", e?.message || "Try again");
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useFocusEffect(useCallback(() => { load(search); }, [load, search]));

  const onTrash = (note: Note) => {
    Alert.alert("Move to Trash", `Move "${note.title || "Untitled"}" to trash?`, [
      { text: "Cancel", style: "cancel" },
      { text: "Trash", style: "destructive", onPress: async () => { try { await toggleTrash(note.id); load(search); } catch { Alert.alert("Error", "Could not move"); } } },
    ]);
  };

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <View style={s.topBar}>
        <TextInput
          style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
          placeholder="Search notes..."
          placeholderTextColor={theme.textMuted}
          value={search}
          onChangeText={setSearch}
          onSubmitEditing={() => load(search)}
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
            <TouchableOpacity onLongPress={() => onTrash(item)}>
              <NoteCard note={item} onPress={() => navigation.navigate("NoteEditor", { note: item })} />
            </TouchableOpacity>
          )}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No notes found.</Text>}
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
  topBar: { padding: spacing.lg },
  search: { borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  empty: { textAlign: "center", marginTop: 40 },
  fab: { position: "absolute", right: spacing.lg, bottom: spacing.xl, width: 56, height: 56, borderRadius: 28, alignItems: "center", justifyContent: "center", elevation: 4 },
  fabText: { color: "#fff", fontSize: 28, fontWeight: "700", lineHeight: 32 },
});