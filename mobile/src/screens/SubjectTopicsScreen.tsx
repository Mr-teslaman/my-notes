import React, { useCallback, useState } from "react";
import {
  View, Text, TextInput, FlatList, TouchableOpacity, StyleSheet,
  ActivityIndicator,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useRoute, useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchTopics, Topic } from "../api/studyApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function SubjectTopicsScreen() {
  const route: any = useRoute();
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const subject = route.params?.subject;
  const [topics, setTopics] = useState<Topic[]>([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  const load = useCallback(async (q?: string) => {
    setLoading(true);
    try {
      const data = await fetchTopics({ subject: subject.id, parent: "null", q });
      setTopics(data);
    } catch (e: any) {
      console.log("Topics error:", e?.message);
    } finally {
      setLoading(false);
    }
  }, [subject?.id]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <TextInput
        style={[s.search, { borderColor: theme.border, color: theme.text, backgroundColor: theme.surface }]}
        placeholder="Search topics or forms..."
        placeholderTextColor={theme.textMuted}
        value={search}
        onChangeText={(t) => { setSearch(t); load(t); }}
        returnKeyType="search"
      />

      {loading ? (
        <ActivityIndicator color={theme.primary} style={{ marginTop: 40 }} />
      ) : (
        <FlatList
          data={topics}
          keyExtractor={(t) => String(t.id)}
          contentContainerStyle={s.list}
          renderItem={({ item }) => {
            const isForm = /^Form\s\d/i.test(item.title);
            return (
              <TouchableOpacity
                style={[s.item, { backgroundColor: theme.card, borderColor: theme.border }]}
                onPress={() => navigation.navigate("TopicSubtopics", { topic: item })}
              >
                <Text style={[s.itemText, { color: theme.text, fontWeight: isForm ? "700" : "500" }]}>
                  {item.title}
                </Text>
                <Text style={{ color: theme.textMuted }}>›</Text>
              </TouchableOpacity>
            );
          }}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No topics found.</Text>}
        />
      )}
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  search: { margin: spacing.lg, borderWidth: 1, borderRadius: radius.md, padding: spacing.md },
  list: { paddingHorizontal: spacing.lg, paddingBottom: 100 },
  item: {
    flexDirection: "row", justifyContent: "space-between", alignItems: "center",
    padding: spacing.md, borderRadius: radius.md, borderWidth: 1, marginBottom: spacing.sm,
  },
  itemText: { fontSize: 15 },
  empty: { textAlign: "center", marginTop: 40 },
});