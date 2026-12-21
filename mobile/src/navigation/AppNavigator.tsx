import React from "react";
import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { createDrawerNavigator } from "@react-navigation/drawer";
import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";

import LoginScreen from "../screens/LoginScreen";
import RegisterScreen from "../screens/RegisterScreen";
import HomeScreen from "../screens/HomeScreen";
import ProfileScreen from "../screens/ProfileScreen";
import AllNotesScreen from "../screens/AllNotesScreen";
import NoteEditorScreen from "../screens/NoteEditorScreen";
import FilteredNotesScreen from "../screens/FilteredNotesScreen";
import CategoriesScreen from "../screens/CategoriesScreen";
import SettingsScreen from "../screens/SettingsScreen";
import StudyHomeScreen from "../screens/StudyHomeScreen";
import SubjectTopicsScreen from "../screens/SubjectTopicsScreen";
import TopicNotesScreen from "../screens/TopicNotesScreen";
import StudyNoteReaderScreen from "../screens/StudyNoteReaderScreen";
import { spacing } from "../theme";

const Stack = createNativeStackNavigator();
const Drawer = createDrawerNavigator();
const Tab = createBottomTabNavigator();
const StudyStack = createNativeStackNavigator();
const NotesStack = createNativeStackNavigator();

function StudyStackNavigator() {
  const { theme } = useTheme();
  return (
    <StudyStack.Navigator
      screenOptions={{
        headerStyle: { backgroundColor: theme.primary },
        headerTintColor: "#fff",
        headerTitleStyle: { fontWeight: "700" },
        headerBackTitle: "Back",
      }}
    >
      <StudyStack.Screen name="StudyHome" component={StudyHomeScreen} options={{ title: "Study Notes" }} />
      <StudyStack.Screen name="SubjectTopics" component={SubjectTopicsScreen} options={{ title: "Topics" }} />
      <StudyStack.Screen name="TopicNotes" component={TopicNotesScreen} options={{ title: "Notes" }} />
      <StudyStack.Screen name="StudyNoteReader" component={StudyNoteReaderScreen} options={{ title: "Read" }} />
    </StudyStack.Navigator>
  );
}

function NotesStackNavigator() {
  const { theme } = useTheme();
  return (
    <NotesStack.Navigator
      screenOptions={{
        headerStyle: { backgroundColor: theme.primary },
        headerTintColor: "#fff",
        headerTitleStyle: { fontWeight: "700" },
      }}
    >
      <NotesStack.Screen name="AllNotes" component={AllNotesScreen} options={{ title: "All Notes" }} />
      <NotesStack.Screen name="NoteEditor" component={NoteEditorScreen} options={{ title: "Note" }} />
    </NotesStack.Navigator>
  );
}

function CustomDrawerContent({ navigation }: any) {
  const { user, logout } = useAuth();
  const { theme } = useTheme();

  const items = [
    { label: "Dashboard", screen: "HomeTab" },
    { label: "All Notes", screen: "NotesTab" },
    { label: "My Favourites", screen: "FavouritesTab" },
    { label: "Pinned Notes", screen: "PinnedTab" },
    { label: "Categories", screen: "CategoriesTab" },
    { label: "Archived Notes", screen: "ArchivedTab" },
    { label: "Trash", screen: "TrashTab" },
    { label: "📚 Study Notes", screen: "StudyTab" },
    { label: "Settings", screen: "SettingsTab" },
    { label: "My Profile", screen: "ProfileTab" },
  ];

  return (
    <View style={{ flex: 1, backgroundColor: theme.background }}>
      <View style={[ds.header, { backgroundColor: theme.primary }]}>
        <Text style={ds.username}>{user?.username}</Text>
        <Text style={ds.email}>{user?.email || "No email"}</Text>
      </View>
      {items.map((it) => (
        <TouchableOpacity
          key={it.label}
          style={ds.item}
          onPress={() => { navigation.navigate(it.screen); navigation.closeDrawer(); }}
        >
          <Text style={[ds.itemText, { color: theme.text }]}>{it.label}</Text>
        </TouchableOpacity>
      ))}
      <TouchableOpacity style={ds.logout} onPress={logout}>
        <Text style={[ds.logoutText, { color: theme.danger }]}>Log Out</Text>
      </TouchableOpacity>
    </View>
  );
}

function MainTabs() {
  const { theme } = useTheme();
  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        headerShown: false,
        tabBarActiveTintColor: theme.primary,
        tabBarInactiveTintColor: theme.textMuted,
        tabBarStyle: { backgroundColor: theme.background, borderTopColor: theme.border },
        tabBarIcon: ({ focused }) => {
          const map: any = {
            HomeTab: "🏠",
            NotesTab: "📝",
            FavouritesTab: "❤️",
            ProfileTab: "👤",
            StudyTab: "📚",
            PinnedTab: "📌",
            CategoriesTab: "🗂️",
            ArchivedTab: "📦",
            TrashTab: "🗑️",
            SettingsTab: "⚙️",
          };
          return <Text style={{ fontSize: 18, opacity: focused ? 1 : 0.5 }}>{map[route.name] || "•"}</Text>;
        },
      })}
    >
      <Tab.Screen name="HomeTab" component={HomeScreen} options={{ title: "Home" }} />
      <Tab.Screen name="NotesTab" component={NotesStackNavigator} options={{ title: "Notes" }} />
      <Tab.Screen name="FavouritesTab" options={{ title: "Favourites" }}>
        {() => <FilteredNotesScreen mode="favourite" />}
      </Tab.Screen>
      <Tab.Screen name="ProfileTab" component={ProfileScreen} options={{ title: "Profile" }} />

      {/* These tabs are reachable from drawer, but hidden from bottom bar */}
      <Tab.Screen name="PinnedTab" options={{ tabBarButton: () => null, title: "Pinned" }}>
        {() => <FilteredNotesScreen mode="pinned" />}
      </Tab.Screen>
      <Tab.Screen name="CategoriesTab" component={CategoriesScreen} options={{ tabBarButton: () => null, title: "Categories" }} />
      <Tab.Screen name="ArchivedTab" options={{ tabBarButton: () => null, title: "Archived" }}>
        {() => <FilteredNotesScreen mode="archived" />}
      </Tab.Screen>
      <Tab.Screen name="TrashTab" options={{ tabBarButton: () => null, title: "Trash" }}>
        {() => <FilteredNotesScreen mode="trash" />}
      </Tab.Screen>
      <Tab.Screen name="StudyTab" component={StudyStackNavigator} options={{ tabBarButton: () => null, title: "Study Notes" }} />
      <Tab.Screen name="SettingsTab" component={SettingsScreen} options={{ tabBarButton: () => null, title: "Settings" }} />
    </Tab.Navigator>
  );
}

function AppDrawer() {
  return (
    <Drawer.Navigator
      drawerContent={(props) => <CustomDrawerContent {...props} />}
      screenOptions={{ headerShown: false }}
    >
      <Drawer.Screen name="MainTabs" component={MainTabs} />
    </Drawer.Navigator>
  );
}

export default function AppNavigator() {
  const { user, loading } = useAuth();
  if (loading) return <Text style={{ marginTop: 60, textAlign: "center" }}>Loading...</Text>;

  return (
    <NavigationContainer>
      <Stack.Navigator screenOptions={{ headerShown: false }}>
        {user ? (
          <Stack.Screen name="AppDrawer" component={AppDrawer} />
        ) : (
          <>
            <Stack.Screen name="Login" component={LoginScreen} />
            <Stack.Screen name="Register" component={RegisterScreen} />
          </>
        )}
      </Stack.Navigator>
    </NavigationContainer>
  );
}

const ds = StyleSheet.create({
  header: { padding: spacing.xl, borderBottomWidth: 1 },
  username: { color: "#fff", fontSize: 18, fontWeight: "700" },
  email: { color: "#e0e7ff", fontSize: 12, marginTop: 2 },
  item: { paddingVertical: spacing.md, paddingHorizontal: spacing.xl },
  itemText: { fontSize: 15 },
  logout: { marginTop: "auto", padding: spacing.xl },
  logoutText: { fontWeight: "700" },
});