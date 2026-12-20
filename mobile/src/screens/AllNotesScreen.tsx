import React, { useState, useCallback } from "react";
import {
  View, Text, TextInput, FlatList, StyleSheet, TouchableOpacity,
  RefreshControl, ActivityIndicator, Alert,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchNotes, toggleTrash, Note } from "../api/notesApi";
import NoteCard from "../components/NoteCard";
import { colors, radius, spacing } from "../theme";

export default function AllNotesScreen({ route }: any) {
  const navigation: any = useNavigation();
  const [notes, setNotes] = useState<Note[]>([]);
  const [search, setSearch] = useState(route?.params?.q || "");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async (q?: string) => {
    try {
      const params: any = {};
      if (q) params.q = q;
      const data = await fetchNotes(params);
      setNotes(data);
    } catch (e: any) {
      Alert.alert("Error loading notes", e?.message || "Try again");
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useFocusEffect(useCallback(() => { load(search); }, [load, search]));

  const onRefresh = () => { setRefreshing(true); load(search); };

  const onTrash = (note: Note) => {
    Alert.alert("Move to Trash", `Move "${note.title || "Untitled"}" to trash?`, [
      { text: "Cancel", style: "cancel" },
      { text: "Trash", style: "destructive", onPress: async () => {
        try { await toggleTrash(note.id); load(search); } catch { Alert.alert("Error", "Could not move"); }
      }},
    ]);
  };

  return (
    <SafeAreaView style={s.safe} edges={["top"]}>
      <View style={s.topBar}>
        <TextInput style={s.search} placeholder="Search notes..." value={search} onChangeText={setSearch} onSubmitEditing={() => load(search)} returnKeyType="search" />
      </View>
      {loading ? (
        <ActivityIndicator style={{ marginTop: 40 }} color={colors.primary} />
      ) : (
        <FlatList
          data={notes}
          keyExtractor={(item) => String(item.id)}
          contentContainerStyle={s.list}
          refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} />}
          renderItem={({ item }) => (
            <TouchableOpacity onLongPress={() => onTrash(item)}>
              <NoteCard note={item} onPress={() => navigation.navigate("NoteEditor", { note: item })} />
            </TouchableOpacity>
          )}
          ListEmptyComponent={<Text style={s.empty}>No notes found.</Text>}
        />
      )}
      <TouchableOpacity style={s.fab} onPress={() => navigation.navigate("NoteEditor")}>
        <Text style={s.fabText}>＋</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.background },
  topBar: { padding: spacing.lg },
  search: { borderWidth: 1, borderColor: colors.border, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  empty: { textAlign: "center", color: colors.textMuted, marginTop: 40 },
  fab: { position: "absolute", right: spacing.lg, bottom: spacing.xl, width: 56, height: 56, borderRadius: 28, backgroundColor: colors.primary, alignItems: "center", justifyContent: "center", elevation: 4 },
  fabText: { color: "#fff", fontSize: 28, fontWeight: "700", lineHeight: 32 },
});