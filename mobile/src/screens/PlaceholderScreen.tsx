import React from "react";
import { View, Text, StyleSheet } from "react-native";
import { colors, spacing } from "../theme";

export default function PlaceholderScreen({ route }: any) {
  return (
    <View style={s.container}>
      <Text style={s.text}>{route.params?.title || "Coming Soon"}</Text>
    </View>
  );
}

const s = StyleSheet.create({
  container: { flex: 1, alignItems: "center", justifyContent: "center", backgroundColor: colors.background, padding: spacing.xl },
  text: { fontSize: 18, fontWeight: "600", color: colors.textMuted },
});