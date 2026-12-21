import React, { useEffect, useState } from "react";
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet, Alert,
  ScrollView, Image,
} from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useNavigation } from "@react-navigation/native";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";
import api from "../api/client";
import { fetchStats } from "../api/notesApi";
import { spacing, radius } from "../theme";

let ImagePicker: any = null;
try {
  ImagePicker = require("expo-image-picker");
} catch {
  ImagePicker = null;
}

export default function ProfileScreen() {
  const { user, logout } = useAuth();
  const { theme } = useTheme();
  const navigation: any = useNavigation();
  const [stats, setStats] = useState({ total: 0, pinned: 0, favourites: 0, archived: 0 });
  const [profile, setProfile] = useState<any>({});
  const [editing, setEditing] = useState(false);
  const [busy, setBusy] = useState(false);

  const loadProfile = async () => {
    try {
      const r = await api.get("/profile/");
      setProfile(r.data);
    } catch (e: any) {
      console.log("Profile load error", e?.response?.status, e?.message);
    }
  };

  useEffect(() => {
    (async () => {
      try { setStats(await fetchStats()); } catch {}
      await loadProfile();
    })();
  }, []);

  const pickImage = async () => {
    if (!ImagePicker) {
      Alert.alert(
        "Image picker unavailable",
        "Install with: npx expo install expo-image-picker"
      );
      return;
    }

    const res = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ImagePicker.MediaTypeOptions?.Images,
      quality: 0.7,
    });

    if (!res.canceled) {
      const uri = res.assets[0].uri;
      const form = new FormData();
      form.append("profile_picture", {
        uri,
        name: "profile.jpg",
        type: "image/jpeg",
      } as any);

      setBusy(true);
      try {
        const r = await api.put("/profile/", form, {
          headers: { "Content-Type": "multipart/form-data" },
        });
        setProfile(r.data);
      } catch (e: any) {
        Alert.alert(
          "Upload failed",
          `Status: ${e?.response?.status || "?"}\n${JSON.stringify(e?.response?.data || e?.message)}`
        );
      } finally {
        setBusy(false);
      }
    }
  };

  const saveProfile = async () => {
    setBusy(true);
    try {
      const r = await api.put(
        "/profile/",
        {
          school: profile.school || "",
          form: profile.form || "",
          gender: profile.gender || "",
          guardian_phone: profile.guardian_phone || "",
        },
        { headers: { "Content-Type": "application/json" } }
      );
      setProfile(r.data);
      setEditing(false);
    } catch (e: any) {
      Alert.alert(
        "Save failed",
        `Status: ${e?.response?.status || "?"}\n${JSON.stringify(e?.response?.data || e?.message)}`
      );
    } finally {
      setBusy(false);
    }
  };

  const confirmLogout = () => {
    Alert.alert("Log out", "Are you sure?", [
      { text: "Cancel", style: "cancel" },
      { text: "Log out", style: "destructive", onPress: logout },
    ]);
  };

  const menu = [
    { label: "Dashboard", icon: "🏠", screen: "HomeTab" },
    { label: "All Notes", icon: "📝", screen: "NotesTab" },
    { label: "Favourites", icon: "❤️", screen: "FavouritesTab" },
    { label: "Pinned Notes", icon: "📌", screen: "PinnedTab" },
    { label: "Categories", icon: "🗂️", screen: "CategoriesTab" },
    { label: "Archived Notes", icon: "📦", screen: "ArchivedTab" },
    { label: "Trash", icon: "🗑️", screen: "TrashTab" },
    { label: "📚 Study Notes", icon: "📚", screen: "StudyTab" },
    { label: "Settings", icon: "⚙️", screen: "SettingsTab" },
  ];

  return (
    <SafeAreaView style={[s.safe, { backgroundColor: theme.background }]} edges={["top"]}>
      <ScrollView contentContainerStyle={s.container}>
        <View style={s.topCard}>
          <TouchableOpacity onPress={pickImage}>
            {profile.profile_picture ? (
              <Image source={{ uri: profile.profile_picture }} style={s.avatarImg} />
            ) : (
              <View style={[s.avatar, { backgroundColor: theme.primary }]}>
                <Text style={s.avatarText}>{user?.username?.[0]?.toUpperCase() || "?"}</Text>
              </View>
            )}
            <Text style={{ color: theme.primary, marginTop: 4, fontSize: 12 }}>
              Tap to change photo
            </Text>
          </TouchableOpacity>
          <Text style={[s.name, { color: theme.text }]}>{user?.username}</Text>
          <Text style={[s.email, { color: theme.textMuted }]}>{user?.email || "No email"}</Text>

          <View style={[s.statsRow, { borderColor: theme.border }]}>
            {["total", "pinned", "favourites", "archived"].map((k) => (
              <View key={k} style={s.statBox}>
                <Text style={[s.statNum, { color: theme.primary }]}>{(stats as any)[k]}</Text>
                <Text style={[s.statLabel, { color: theme.textMuted }]}>
                  {k[0].toUpperCase() + k.slice(1)}
                </Text>
              </View>
            ))}
          </View>
        </View>

        <Text style={[s.sectionTitle, { color: theme.text }]}>Student Profile</Text>

        {!editing ? (
          <View>
            <Text style={[s.info, { color: theme.text }]}>School: {profile.school || "—"}</Text>
            <Text style={[s.info, { color: theme.text }]}>Form: {profile.form || "—"}</Text>
            <Text style={[s.info, { color: theme.text }]}>Gender: {profile.gender || "—"}</Text>
            <Text style={[s.info, { color: theme.text }]}>Guardian phone: {profile.guardian_phone || "—"}</Text>
            <TouchableOpacity
              style={[s.editBtn, { backgroundColor: theme.primary }]}
              onPress={() => setEditing(true)}
            >
              <Text style={s.editText}>Edit Profile</Text>
            </TouchableOpacity>
          </View>
        ) : (
          <View>
            <TextInput
              style={[s.input, { borderColor: theme.border, color: theme.text }]}
              placeholder="School"
              placeholderTextColor={theme.textMuted}
              value={profile.school || ""}
              onChangeText={(t) => setProfile({ ...profile, school: t })}
            />
            <TextInput
              style={[s.input, { borderColor: theme.border, color: theme.text }]}
              placeholder="Form"
              placeholderTextColor={theme.textMuted}
              value={profile.form || ""}
              onChangeText={(t) => setProfile({ ...profile, form: t })}
            />
            <TextInput
              style={[s.input, { borderColor: theme.border, color: theme.text }]}
              placeholder="Gender (M/F)"
              placeholderTextColor={theme.textMuted}
              value={profile.gender || ""}
              onChangeText={(t) => setProfile({ ...profile, gender: t })}
            />
            <TextInput
              style={[s.input, { borderColor: theme.border, color: theme.text }]}
              placeholder="Guardian phone"
              placeholderTextColor={theme.textMuted}
              value={profile.guardian_phone || ""}
              onChangeText={(t) => setProfile({ ...profile, guardian_phone: t })}
            />
            <TouchableOpacity
              style={[s.editBtn, { backgroundColor: theme.primary }]}
              onPress={saveProfile}
              disabled={busy}
            >
              <Text style={s.editText}>{busy ? "Saving..." : "Save"}</Text>
            </TouchableOpacity>
            <TouchableOpacity
              style={[s.editBtn, { backgroundColor: theme.surface, borderWidth: 1, borderColor: theme.border }]}
              onPress={() => setEditing(false)}
            >
              <Text style={[s.editText, { color: theme.text }]}>Cancel</Text>
            </TouchableOpacity>
          </View>
        )}

        <Text style={[s.sectionTitle, { color: theme.text }]}>Quick Links</Text>
        {menu.map((m) => (
          <TouchableOpacity
            key={m.screen}
            style={[s.menuItem, { borderBottomColor: theme.border }]}
            onPress={() => navigation.navigate(m.screen)}
          >
            <Text style={s.menuIcon}>{m.icon}</Text>
            <Text style={[s.menuLabel, { color: theme.text }]}>{m.label}</Text>
            <Text style={{ color: theme.textMuted }}>›</Text>
          </TouchableOpacity>
        ))}

        <TouchableOpacity
          style={[s.logoutBtn, { backgroundColor: theme.danger }]}
          onPress={confirmLogout}
        >
          <Text style={s.logoutText}>Log Out</Text>
        </TouchableOpacity>
      </ScrollView>
    </SafeAreaView>
  );
}

const s = StyleSheet.create({
  safe: { flex: 1 },
  container: { padding: spacing.lg, paddingBottom: 100 },
  topCard: { alignItems: "center", paddingVertical: spacing.xl },
  avatar: { width: 96, height: 96, borderRadius: 48, alignItems: "center", justifyContent: "center" },
  avatarImg: { width: 96, height: 96, borderRadius: 48 },
  avatarText: { color: "#fff", fontSize: 40, fontWeight: "700" },
  name: { fontSize: 22, fontWeight: "700" },
  email: { fontSize: 14, marginTop: spacing.xs },
  statsRow: {
    flexDirection: "row", width: "100%", justifyContent: "space-around",
    marginTop: spacing.xl, paddingVertical: spacing.lg,
    borderTopWidth: 1, borderBottomWidth: 1,
  },
  statBox: { alignItems: "center" },
  statNum: { fontSize: 20, fontWeight: "700" },
  statLabel: { fontSize: 12, marginTop: 2 },
  sectionTitle: { fontSize: 16, fontWeight: "700", marginTop: spacing.xl, marginBottom: spacing.sm },
  info: { fontSize: 14, marginBottom: 4 },
  input: { borderWidth: 1, borderRadius: radius.md, padding: spacing.md, marginBottom: spacing.sm },
  editBtn: { padding: spacing.md, borderRadius: radius.md, alignItems: "center", marginTop: spacing.sm },
  editText: { color: "#fff", fontWeight: "700" },
  menuItem: { flexDirection: "row", alignItems: "center", paddingVertical: spacing.md, borderBottomWidth: 1 },
  menuIcon: { fontSize: 20, width: 32 },
  menuLabel: { flex: 1, fontSize: 15 },
  logoutBtn: { marginTop: spacing.xl, padding: spacing.md, borderRadius: radius.md, alignItems: "center" },
  logoutText: { color: "#fff", fontWeight: "700", fontSize: 16 },
});