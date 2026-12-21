import React, { useEffect, useState } from "react";
import { View, Text, TextInput, FlatList, TouchableOpacity, StyleSheet, ActivityIndicator } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation, useRoute } from "@react-navigation/native";
import { globalSearch } from "../api/studyApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function GlobalSearchScreen() {
  const route: any = useRoute();
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const [q, setQ] = useState(route.params?.q || "");
  const [data, setData] = useState<any>({ subjects: [], topics: [], notes: [] });
  const [loading, setLoading] = useState(false);

  const run = async (text: string) => {
    if (!text.trim()) { setData({ subjects: [], topics: [], notes: [] }); return; }
    setLoading(true);
    try { setData(await globalSearch(text.trim())); }
    catch (e: any) { console.log("Search error:", e?.message); }
    finally { setLoading(false); }
  };

  useEffect(() => { run(q); }, []);

  const total = data.subjects.length + data.topics.length + data.notes.length;

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <TextInput
        style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
        placeholder="Search subjects, topics, notes..."
        placeholderTextColor={theme.textMuted}
        value={q}
        onChangeText={setQ}
        onSubmitEditing={() => run(q)}
        returnKeyType="search"
      />
      {loading ? (
        <ActivityIndicator color={theme.primary} style={{ marginTop: 40 }} />
      ) : total === 0 && q.trim() ? (
        <View style={s.emptyBox}>
          <Text style={[s.empty, { color: theme.textMuted }]}>"{q}" not found.</Text>
          <Text style={[s.emptySub, { color: theme.textMuted }]}>Try related keywords like "Evolution", "Algebra", "Photosynthesis".</Text>
        </View>
      ) : (
        <FlatList
          data={[
            ...data.subjects.map((x: any) => ({ ...x, kind: "subject" })),
            ...data.topics.map((x: any) => ({ ...x, kind: "topic" })),
            ...data.notes.map((x: any) => ({ ...x, kind: "note" })),
          ]}
          keyExtractor={(item: any, i) => `${item.kind}-${item.id}-${i}`}
          contentContainerStyle={s.list}
          renderItem={({ item }: any) => (
            <TouchableOpacity
              style={[s.card, { backgroundColor: theme.card, borderColor: theme.border }]}
              onPress={() => {
                if (item.kind === "subject")
                  navigation.navigate("SubjectTopics", { subject: { id: item.id, name: item.name, icon: item.icon } });
                else if (item.kind === "topic")
                  navigation.navigate("TopicNotes", { topic: { id: item.id, title: item.title } });
                else
                  navigation.navigate("StudyNoteReader", { noteId: item.id });
              }}
            >
              <Text style={[s.kind, { color: theme.primary }]}>{item.kind.toUpperCase()}</Text>
              <Text style={[s.title, { color: theme.text }]}>{item.name || item.title}</Text>
              {item.subject ? <Text style={{ color: theme.textMuted }}>{item.subject}</Text> : null}
            </TouchableOpacity>
          )}
        />
      )}
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  search: { margin: spacing.lg, borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  card: { padding: spacing.md, borderWidth: 1, borderRadius: radius.md, marginBottom: spacing.md },
  kind: { fontSize: 11, fontWeight: "700", marginBottom: 2 },
  title: { fontSize: 16, fontWeight: "600" },
  emptyBox: { alignItems: "center", marginTop: 40, padding: spacing.lg },
  empty: { fontSize: 16, fontWeight: "600" },
  emptySub: { marginTop: spacing.sm, textAlign: "center" },
});