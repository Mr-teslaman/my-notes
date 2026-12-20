import React, { useState } from "react";
import {
  View, TextInput, TouchableOpacity, Text, StyleSheet, ScrollView,
  Alert, KeyboardAvoidingView, Platform, Share,
} from "react-native";
import { useNavigation, useRoute } from "@react-navigation/native";
import { createNote, updateNote, Note } from "../api/notesApi";
import { useTheme } from "../context/ThemeContext";
import { radius, spacing } from "../theme";

export default function NoteEditorScreen() {
  const navigation: any = useNavigation();
  const route: any = useRoute();
  const existing: Note | undefined = route.params?.note;
  const { theme } = useTheme();
  const [title, setTitle] = useState(existing?.title || "");
  const [content, setContent] = useState(existing?.content || "");
  const [busy, setBusy] = useState(false);

  const save = async () => {
    setBusy(true);
    try {
      if (existing?.id) await updateNote(existing.id, { title, content });
      else await createNote({ title, content });
      navigation.goBack();
    } catch (e: any) {
      Alert.alert("Error", e?.response?.data ? JSON.stringify(e.response.data) : e?.message);
    } finally {
      setBusy(false);
    }
  };

  const shareNote = async () => {
    try {
      await Share.share({ message: `${title}\n\n${content}` });
    } catch (e: any) {
      Alert.alert("Share failed", e?.message || "Try again");
    }
  };

  return (
    <KeyboardAvoidingView style={{ flex: 1, backgroundColor: theme.background }} behavior={Platform.OS === "ios" ? "padding" : undefined}>
      <View style={s.container}>
        <View style={s.topRow}>
          <TextInput
            style={[s.title, { color: theme.text, borderBottomColor: theme.border }]}
            placeholder="Note title"
            placeholderTextColor={theme.textMuted}
            value={title}
            onChangeText={setTitle}
          />
          <TouchableOpacity onPress={shareNote}>
            <Text style={{ color: theme.primary, fontWeight: "600" }}>Share</Text>
          </TouchableOpacity>
        </View>

        <ScrollView style={s.body} keyboardShouldPersistTaps="handled">
          <TextInput
            style={[s.content, { color: theme.text }]}
            placeholder="Start writing..."
            placeholderTextColor={theme.textMuted}
            value={content}
            onChangeText={setContent}
            multiline
            textAlignVertical="top"
          />
        </ScrollView>

        <TouchableOpacity style={[s.saveBtn, { backgroundColor: theme.primary }]} onPress={save} disabled={busy}>
          <Text style={s.saveText}>{busy ? "Saving..." : "Save Note"}</Text>
        </TouchableOpacity>
      </View>
    </KeyboardAvoidingView>
  );
}

const s = StyleSheet.create({
  container: { flex: 1, padding: spacing.lg },
  topRow: { flexDirection: "row", alignItems: "center", marginBottom: spacing.md },
  title: { fontSize: 22, fontWeight: "700", borderBottomWidth: 1, paddingVertical: spacing.sm, flex: 1, marginRight: spacing.md },
  body: { flex: 1 },
  content: { fontSize: 16, minHeight: 300 },
  saveBtn: { padding: spacing.md, borderRadius: radius.md, alignItems: "center", marginTop: spacing.md },
  saveText: { color: "#fff", fontWeight: "700" },
});