import React from "react";
import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { createDrawerNavigator } from "@react-navigation/drawer";
import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";


import TopicSubtopicsScreen from "../screens/TopicSubtopicsScreen";
import LoginScreen from "../screens/LoginScreen";
import RegisterScreen from "../screens/RegisterScreen";
import HomeScreen from "../screens/HomeScreen";
import ProfileScreen from "../screens/ProfileScreen";
import AllNotesScreen from "../screens/AllNotesScreen";
import NoteEditorScreen from "../screens/NoteEditorScreen";
import FilteredNotesScreen from "../screens/FilteredNotesScreen";
import GlobalSearchScreen from "../screens/GlobalSearchScreen";
import CategoriesScreen from "../screens/CategoriesScreen";
import SettingsScreen from "../screens/SettingsScreen";
import StudyHomeScreen from "../screens/StudyHomeScreen";
import SubjectTopicsScreen from "../screens/SubjectTopicsScreen";
import TopicNotesScreen from "../screens/TopicNotesScreen";
import StudyNoteReaderScreen from "../screens/StudyNoteReaderScreen";
import { spacing } from "../theme";

const RootStack = createNativeStackNavigator();
const Drawer = createDrawerNavigator();
const Tab = createBottomTabNavigator();
const NotesStack = createNativeStackNavigator();
const StudyStack = createNativeStackNavigator();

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
      <StudyStack.Screen name="TopicSubtopics" component={TopicSubtopicsScreen} options={{ title: "Topics" }} />
    </StudyStack.Navigator>
  );
}

function FavouriteScreen() { return <FilteredNotesScreen mode="favourite" />; }
function PinnedScreen() { return <FilteredNotesScreen mode="pinned" />; }
function ArchivedScreen() { return <FilteredNotesScreen mode="archived" />; }
function TrashScreen() { return <FilteredNotesScreen mode="trash" />; }

function CustomDrawerContent({ navigation }: any) {
  const { user, logout } = useAuth();
  const { theme } = useTheme();

  const items = [
    { label: "Dashboard", tab: "HomeTab" },
    { label: "All Notes", tab: "NotesTab" },
    { label: "My Favourites", tab: "FavouritesTab" },
    { label: "Pinned Notes", tab: "PinnedTab" },
    { label: "Categories", tab: "CategoriesTab" },
    { label: "Archived Notes", tab: "ArchivedTab" },
    { label: "Trash", tab: "TrashTab" },
    { label: "📚 Study Notes", tab: "StudyTab" },
    { label: "Settings", tab: "SettingsTab" },
    { label: "My Profile", tab: "ProfileTab" },
  ];

  const go = (tab: string) => {
    // navigate into MainTabs then switch to the target tab
    navigation.navigate("MainTabs", { screen: tab });
    navigation.closeDrawer();
  };

  return (
    <View style={{ flex: 1, backgroundColor: theme.background }}>
      <View style={[ds.header, { backgroundColor: theme.primary }]}>
        <Text style={ds.username}>{user?.username}</Text>
        <Text style={ds.email}>{user?.email || "No email"}</Text>
      </View>
      {items.map((it) => (
        <TouchableOpacity key={it.tab} style={ds.item} onPress={() => go(it.tab)}>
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
          const map: any = { HomeTab: "🏠", NotesTab: "📝", FavouritesTab: "❤️", ProfileTab: "👤" };
          return <Text style={{ fontSize: 18, opacity: focused ? 1 : 0.5 }}>{map[route.name] || "•"}</Text>;
        },
      })}
    >
      <Tab.Screen name="HomeTab" component={HomeScreen} options={{ title: "Home" }} />
      <Tab.Screen name="NotesTab" component={NotesStackNavigator} options={{ title: "Notes" }} />
      <Tab.Screen name="FavouritesTab" component={FavouriteScreen} options={{ title: "Favourites" }} />
      <Tab.Screen name="ProfileTab" component={ProfileScreen} options={{ title: "Profile" }} />

      <Tab.Screen name="PinnedTab" component={PinnedScreen} options={{ tabBarButton: () => null, title: "Pinned" }} />
      <Tab.Screen name="CategoriesTab" component={CategoriesScreen} options={{ tabBarButton: () => null, title: "Categories" }} />
      <Tab.Screen name="ArchivedTab" component={ArchivedScreen} options={{ tabBarButton: () => null, title: "Archived" }} />
      <Tab.Screen name="TrashTab" component={TrashScreen} options={{ tabBarButton: () => null, title: "Trash" }} />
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
      <RootStack.Navigator screenOptions={{ headerShown: false }}>
        {user ? (
          <RootStack.Screen name="AppDrawer" component={AppDrawer} />
        ) : (
          <>
            <RootStack.Screen name="Login" component={LoginScreen} />
            <RootStack.Screen name="Register" component={RegisterScreen} />
          </>
        )}
      </RootStack.Navigator>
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