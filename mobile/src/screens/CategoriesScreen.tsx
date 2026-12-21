import React, { useState, useCallback } from "react";
import { View, Text, TextInput, FlatList, TouchableOpacity, StyleSheet, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useFocusEffect } from "@react-navigation/native";
import { fetchCategories, createCategory, deleteCategory } from "../api/notesApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function CategoriesScreen() {
  const { theme } = useTheme();
  const [cats, setCats] = useState<any[]>([]);
  const [name, setName] = useState("");

  const load = useCallback(async () => {
    try { setCats(await fetchCategories()); } catch {}
  }, []);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const add = async () => {
    if (!name.trim()) return;
    try { await createCategory(name.trim()); setName(""); load(); }
    catch (e: any) { Alert.alert("Error", e?.message || "Could not add"); }
  };

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <Text style={[s.title, { color: theme.text }]}>Categories</Text>
      <View style={s.row}>
        <TextInput
          style={[s.input, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
          placeholder="New category"
          placeholderTextColor={theme.textMuted}
          value={name}
          onChangeText={setName}
        />
        <TouchableOpacity style={[s.addBtn, { backgroundColor: theme.primary }]} onPress={add}>
          <Text style={{ color: "#fff", fontWeight: "700" }}>Add</Text>
        </TouchableOpacity>
      </View>
      <FlatList
        data={cats}
        keyExtractor={(i) => String(i.id)}
        contentContainerStyle={s.list}
        renderItem={({ item }) => (
          <View style={[s.cat, { borderBottomColor: theme.border }]}>
            <Text style={[s.catName, { color: theme.text }]}>{item.name}</Text>
            <TouchableOpacity onPress={async () => { await deleteCategory(item.id); load(); }}>
              <Text style={{ color: theme.danger }}>Delete</Text>
            </TouchableOpacity>
          </View>
        )}
        ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No categories yet.</Text>}
      />
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  title: { fontSize: 20, fontWeight: "700", padding: spacing.lg, paddingBottom: 0 },
  row: { flexDirection: "row", padding: spacing.lg, gap: spacing.sm },
  input: { flex: 1, borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  addBtn: { paddingHorizontal: spacing.lg, justifyContent: "center", borderRadius: radius.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  cat: { flexDirection: "row", justifyContent: "space-between", padding: spacing.md, borderBottomWidth: 1 },
  catName: { fontSize: 16 },
  empty: { textAlign: "center", marginTop: 40 },
});