import React, { useCallback, useState } from "react";
import {
  View, Text, FlatList, TouchableOpacity, StyleSheet, ActivityIndicator,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useRoute, useNavigation, useFocusEffect } from "@react-navigation/native";
import { fetchStudyNotes, StudyNote } from "../api/studyApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function TopicNotesScreen() {
  const route: any = useRoute();
  const navigation: any = useNavigation();
  const { theme } = useTheme();
  const topic = route.params?.topic;
  const [notes, setNotes] = useState<StudyNote[]>([]);
  const [loading, setLoading] = useState(true);

  const load = useCallback(async () => {
    try {
      setNotes(await fetchStudyNotes({ topic: topic.id }));
    } catch (e: any) {
      console.log("Study notes error:", e?.message);
    } finally {
      setLoading(false);
    }
  }, [topic?.id]);

  useFocusEffect(useCallback(() => { load(); }, [load]));

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <Text style={[s.header, { color: theme.primary }]}>{topic?.title}</Text>
      {loading ? (
        <ActivityIndicator color={theme.primary} style={{ marginTop: 40 }} />
      ) : (
        <FlatList
          data={notes}
          keyExtractor={(n) => String(n.id)}
          contentContainerStyle={s.list}
          renderItem={({ item }) => (
            <TouchableOpacity
              style={[s.card, { backgroundColor: theme.card, borderColor: theme.border }]}
              onPress={() => navigation.navigate("StudyNoteReader", { noteId: item.id })}
            >
              <Text style={[s.title, { color: theme.text }]}>{item.title}</Text>
              <Text style={[s.preview, { color: theme.textMuted }]} numberOfLines={2}>
                {item.introduction || item.content}
              </Text>
            </TouchableOpacity>
          )}
          ListEmptyComponent={<Text style={[s.empty, { color: theme.textMuted }]}>No notes in this topic yet.</Text>}
        />
      )}
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  header: { fontSize: 20, fontWeight: "700", padding: spacing.lg },
  list: { paddingHorizontal: spacing.lg },
  card: { padding: spacing.md, borderRadius: radius.md, borderWidth: 1, marginBottom: spacing.md },
  title: { fontSize: 16, fontWeight: "600" },
  preview: { fontSize: 13, marginTop: spacing.xs },
  empty: { textAlign: "center", marginTop: 40 },
});