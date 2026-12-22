import React, { useEffect, useState } from "react";
import {
  View, Text, ScrollView, StyleSheet, TouchableOpacity, ActivityIndicator,
  Alert, Linking,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useRoute, useNavigation } from "@react-navigation/native";
import {
  fetchStudyNote, StudyNote, addBookmark, removeBookmark, fetchBookmarks, markProgress,
} from "../api/studyApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function StudyNoteReaderScreen() {
  const route: any = useRoute();
  const navigation: any = useNavigation();
  const noteId: number = route.params?.noteId;
  const nextNoteId: number | undefined = route.params?.nextNoteId;
  const prevNoteId: number | undefined = route.params?.prevNoteId;
  const { theme } = useTheme();
  const [note, setNote] = useState<StudyNote | null>(null);
  const [loading, setLoading] = useState(true);
  const [bookmarkId, setBookmarkId] = useState<number | null>(null);

  useEffect(() => {
    (async () => {
      setLoading(true);
      try {
        const [n, marks] = await Promise.all([fetchStudyNote(noteId), fetchBookmarks()]);
        setNote(n);
        const found = marks.find((m: any) => m.study_note === noteId);
        setBookmarkId(found?.id || null);
        try { await markProgress(n.topic, true); } catch {}
      } catch (e: any) {
        Alert.alert("Error", e?.message || "Could not load note");
      } finally {
        setLoading(false);
      }
    })();
  }, [noteId]);

  const toggleBookmark = async () => {
    try {
      if (bookmarkId) { await removeBookmark(bookmarkId); setBookmarkId(null); }
      else { const b = await addBookmark(noteId); setBookmarkId(b.id); }
    } catch (e: any) {
      Alert.alert("Bookmark error", e?.message || "Try again");
    }
  };

  const openAttachment = async (url: string) => {
    try {
      const supported = await Linking.canOpenURL(url);
      if (supported) await Linking.openURL(url);
      else Alert.alert("Cannot open", url);
    } catch {
      Alert.alert("Error", "Could not open file");
    }
  };

  if (loading) {
    return (
      <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]}>
        <ActivityIndicator style={{ marginTop: 60 }} color={theme.primary} />
      </SafeAreaView>
    );
  }
  if (!note) {
    return (
      <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]}>
        <Text style={[s.empty, { color: theme.textMuted }]}>Note not found.</Text>
      </SafeAreaView>
    );
  }

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["bottom"]}>
      <ScrollView contentContainerStyle={s.container}>
        <View style={s.titleRow}>
          <Text style={[s.title, { color: theme.text }]}>{note.title}</Text>
          <TouchableOpacity onPress={toggleBookmark}>
            <Text style={s.bookmark}>{bookmarkId ? "🔖" : "📑"}</Text>
          </TouchableOpacity>
        </View>

        {note.introduction ? (<><Text style={[s.section, { color: theme.primary }]}>Introduction</Text><Text style={[s.body, { color: theme.text }]}>{note.introduction}</Text></>) : null}
        {note.objectives ? (<><Text style={[s.section, { color: theme.primary }]}>Learning Objectives</Text><Text style={[s.body, { color: theme.text }]}>{note.objectives}</Text></>) : null}
        <Text style={[s.section, { color: theme.primary }]}>Notes</Text>
        <Text style={[s.body, { color: theme.text }]}>{note.content}</Text>
        {note.summary ? (<><Text style={[s.section, { color: theme.primary }]}>Summary</Text><Text style={[s.body, { color: theme.text }]}>{note.summary}</Text></>) : null}

        {note.questions?.length ? (
          <>
            <Text style={[s.section, { color: theme.primary }]}>Revision Questions</Text>
            {note.questions.map((q) => (
              <View key={q.id} style={[s.qCard, { backgroundColor: theme.surface, borderColor: theme.border }]}>
                <Text style={[s.qText, { color: theme.text }]}>Q: {q.question}</Text>
                {q.answer ? <Text style={[s.aText, { color: theme.textMuted }]}>A: {q.answer}</Text> : null}
              </View>
            ))}
          </>
        ) : null}

        {note.attachments?.length ? (
          <>
            <Text style={[s.section, { color: theme.primary }]}>Downloads / Attachments</Text>
            {note.attachments.map((a) => (
              <TouchableOpacity
                key={a.id}
                style={[s.attCard, { backgroundColor: theme.surface, borderColor: theme.border }]}
                onPress={() => openAttachment(a.file_url)}
              >
                <Text style={[s.attTitle, { color: theme.text }]}>📄 {a.title}</Text>
                <Text style={{ color: theme.primary, fontSize: 12 }}>Tap to open / download</Text>
              </TouchableOpacity>
            ))}
          </>
        ) : null}

        <View style={s.navRow}>
          <TouchableOpacity
            style={[s.navBtn, { backgroundColor: theme.surface, borderColor: theme.border }, !prevNoteId && { opacity: 0.4 }]}
            disabled={!prevNoteId}
            onPress={() => prevNoteId && navigation.replace("StudyNoteReader", { noteId: prevNoteId })}
          >
            <Text style={[s.navText, { color: theme.primary }]}>‹ Previous</Text>
          </TouchableOpacity>
          <TouchableOpacity
            style={[s.navBtn, { backgroundColor: theme.primary, borderColor: theme.primary }, !nextNoteId && { opacity: 0.4 }]}
            disabled={!nextNoteId}
            onPress={() => nextNoteId && navigation.replace("StudyNoteReader", { noteId: nextNoteId })}
          >
            <Text style={[s.navText, { color: "#fff" }]}>Next ›</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  container: { padding: spacing.lg, paddingBottom: 80 },
  titleRow: { flexDirection: "row", justifyContent: "space-between", alignItems: "center", marginBottom: spacing.md },
  title: { fontSize: 22, fontWeight: "700", flex: 1 },
  bookmark: { fontSize: 24, marginLeft: spacing.md },
  section: { fontSize: 16, fontWeight: "700", marginTop: spacing.lg, marginBottom: spacing.sm },
  body: { fontSize: 15, lineHeight: 22 },
  qCard: { borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.sm, borderWidth: 1 },
  qText: { fontWeight: "600" },
  aText: { marginTop: spacing.xs },
  attCard: { borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.sm, borderWidth: 1 },
  attTitle: { fontWeight: "600" },
  empty: { textAlign: "center", marginTop: 40 },
  navRow: { flexDirection: "row", justifyContent: "space-between", marginTop: spacing.xl, gap: spacing.md },
  navBtn: { flex: 1, padding: spacing.md, borderRadius: radius.md, borderWidth: 1, alignItems: "center" },
  navText: { fontWeight: "700" },
});