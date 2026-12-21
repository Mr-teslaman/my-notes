import React, { useCallback, useState } from "react";
import {
  View, Text, FlatList, TouchableOpacity, StyleSheet,
  ActivityIndicator, RefreshControl, TextInput,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchSubjects, Subject } from "../api/studyApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function StudyHomeScreen() {
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const [subjects, setSubjects] = useState<Subject[]>([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [search, setSearch] = useState("");

  const load = useCallback(async () => {
    try { setSubjects(await fetchSubjects()); }
    catch (e: any) { console.log("Subjects error:", e?.message); }
    finally { setLoading(false); setRefreshing(false); }
  }, []);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  const filtered = subjects.filter((s) =>
    s.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <TextInput
        style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
        placeholder="Search subjects..."
        placeholderTextColor={theme.textMuted}
        value={search}
        onChangeText={setSearch}
      />
      {loading ? (
        <ActivityIndicator color={theme.primary} style={{ marginTop: 40 }} />
      ) : (
        <FlatList
          data={filtered}
          keyExtractor={(item) => String(item.id)}
          numColumns={2}
          columnWrapperStyle={{ gap: spacing.md }}
          contentContainerStyle={s.list}
          refreshControl={<RefreshControl refreshing={refreshing} onRefresh={() => { setRefreshing(true); load(); }} colors={[theme.primary]} />}
          renderItem={({ item }) => (
            <TouchableOpacity
              style={[s.card, { backgroundColor: theme.card, borderColor: theme.border }]}
              onPress={() => navigation.navigate("SubjectTopics", { subject: item })}
            >
              <Text style={s.icon}>{item.icon || "📘"}</Text>
              <Text style={[s.name, { color: theme.text }]} numberOfLines={2}>{item.name}</Text>
            </TouchableOpacity>
          )}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No subjects yet.</Text>}
        />
      )}
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  search: { margin: spacing.lg, borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  card: { flex: 1, borderRadius: radius.lg, borderWidth: 1, padding: spacing.lg, alignItems: "center", marginBottom: spacing.md },
  icon: { fontSize: 32, marginBottom: spacing.sm },
  name: { fontSize: 14, fontWeight: "600", textAlign: "center" },
  empty: { textAlign: "center", marginTop: 40 },
});