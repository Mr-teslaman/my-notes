import React from "react";
import { View, Text, StyleSheet } from "react-native";
import { colors, radius, spacing } from "../theme";

export default function StatCard({ label, value }: { label: string; value: number }) {
  return (
    <View style={s.card}>
      <Text style={s.value}>{value}</Text>
      <Text style={s.label}>{label}</Text>
    </View>
  );
}

const s = StyleSheet.create({
  card: {
    flex: 1,
    backgroundColor: colors.card,
    borderRadius: radius.lg,
    padding: spacing.lg,
    borderWidth: 1,
    borderColor: colors.border,
    marginHorizontal: spacing.xs,
  },
  value: { fontSize: 24, fontWeight: "700", color: colors.primary },
  label: { fontSize: 12, color: colors.textMuted, marginTop: spacing.xs },
});