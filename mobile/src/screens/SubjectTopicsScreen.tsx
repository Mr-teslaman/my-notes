import React, { useCallback, useState } from "react";
import {
  View, Text, FlatList, TouchableOpacity, StyleSheet, ActivityIndicator,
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
  const [loading, setLoading] = useState(true);

  const load = useCallback(async () => {
    try {
      setTopics(await fetchTopics(subject.id));
    } catch (e: any) {
      console.log("Topics error:", e?.message);
    } finally {
      setLoading(false);
    }
  }, [subject?.id]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <Text style={[s.header, { color: theme.primary }]}>
        {subject?.icon || "📘"} {subject?.name}
      </Text>
      {loading ? (
        <ActivityIndicator color={theme.primary} style={{ marginTop: 40 }} />
      ) : (
        <FlatList
          data={topics}
          keyExtractor={(t) => String(t.id)}
          contentContainerStyle={s.list}
          renderItem={({ item }) => (
            <TouchableOpacity
              style={[s.item, { backgroundColor: theme.card, borderColor: theme.border }]}
              onPress={() => navigation.navigate("TopicNotes", { topic: item })}
            >
              <Text style={[s.itemText, { color: theme.text }]}>{item.title}</Text>
              <Text style={{ color: theme.textMuted }}>›</Text>
            </TouchableOpacity>
          )}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No topics yet.</Text>}
        />
      )}
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  header: { fontSize: 20, fontWeight: "700", padding: spacing.lg },
  list: { paddingHorizontal: spacing.lg },
  item: {
    flexDirection: "row", justifyContent: "space-between", alignItems: "center",
    padding: spacing.md, borderRadius: radius.md, borderWidth: 1, marginBottom: spacing.sm,
  },
  itemText: { fontSize: 15 },
  empty: { textAlign: "center", marginTop: 40 },
});