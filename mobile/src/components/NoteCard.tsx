import React from "react";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { colors, radius, spacing } from "../theme";
import { Note } from "../api/notesApi";

export default function NoteCard({ note, onPress }: { note: Note; onPress?: () => void }) {
  return (
    <TouchableOpacity style={[s.card, { backgroundColor: note.color || colors.card }]} onPress={onPress} activeOpacity={0.8}>
      <View style={s.row}>
        <Text style={s.title} numberOfLines={1}>{note.title || "(Untitled)"}</Text>
        <View style={s.badges}>
          {note.is_pinned && <Text style={s.badge}>📌</Text>}
          {note.is_favourite && <Text style={s.badge}>❤️</Text>}
        </View>
      </View>
      <Text style={s.content} numberOfLines={2}>{note.content}</Text>
      <Text style={s.meta}>{note.category_name || "Uncategorized"}</Text>
    </TouchableOpacity>
  );
}

const s = StyleSheet.create({
  card: { borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.md, borderWidth: 1, borderColor: colors.border },
  row: { flexDirection: "row", justifyContent: "space-between", alignItems: "center" },
  title: { fontSize: 16, fontWeight: "600", color: colors.text, flex: 1 },
  badges: { flexDirection: "row" },
  badge: { fontSize: 14, marginLeft: spacing.xs },
  content: { fontSize: 13, color: colors.textMuted, marginTop: spacing.xs },
  meta: { fontSize: 11, color: colors.primary, marginTop: spacing.sm },
});