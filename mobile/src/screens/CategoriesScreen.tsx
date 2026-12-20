import React, { useState, useCallback } from "react";
import { View, Text, TextInput, FlatList, TouchableOpacity, StyleSheet, Alert } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useFocusEffect } from "@react-navigation/native";
import { fetchCategories, createCategory, deleteCategory } from "../api/notesApi";
import { colors, radius, spacing } from "../theme";

export default function CategoriesScreen() {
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
    <SafeAreaView style={s.safe} edges={["top"]}>
      <View style={s.row}>
        <TextInput style={s.input} placeholder="New category" value={name} onChangeText={setName} />
        <TouchableOpacity style={s.addBtn} onPress={add}><Text style={{ color: "#fff" }}>Add</Text></TouchableOpacity>
      </View>
      <FlatList
        data={cats}
        keyExtractor={(i) => String(i.id)}
        contentContainerStyle={s.list}
        renderItem={({ item }) => (
          <View style={s.cat}>
            <Text style={s.catName}>{item.name}</Text>
            <TouchableOpacity onPress={async () => { await deleteCategory(item.id); load(); }}>
              <Text style={{ color: colors.danger }}>Delete</Text>
            </TouchableOpacity>
          </View>
        )}
        ListEmptyComponent={<Text style={s.empty}>No categories yet.</Text>}
      />
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.background },
  row: { flexDirection: "row", padding: spacing.lg, gap: spacing.sm },
  input: { flex: 1, borderWidth: 1, borderColor: colors.border, borderRadius: radius.md, padding: spacing.md },
  addBtn: { backgroundColor: colors.primary, paddingHorizontal: spacing.lg, justifyContent: "center", borderRadius: radius.md },
  list: { paddingHorizontal: spacing.lg },
  cat: { flexDirection: "row", justifyContent: "space-between", padding: spacing.md, borderBottomWidth: 1, borderBottomColor: colors.border },
  catName: { fontSize: 16, color: colors.text },
  empty: { textAlign: "center", color: colors.textMuted, marginTop: 40 },
});