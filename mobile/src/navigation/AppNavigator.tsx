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
import PlaceholderScreen from "../screens/PlaceholderScreen";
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

function CustomDrawerContent({ navigation }: any) {
  const { user, logout } = useAuth();
  const { theme } = useTheme();

  const items = [
    { label: "Dashboard", screen: "HomeTabs" },
    { label: "All Notes", screen: "AllNotes" },
    { label: "My Favourites", screen: "FavouritesTab" },
    { label: "Pinned Notes", screen: "Pinned" },
    { label: "Categories", screen: "Categories" },
    { label: "Archived Notes", screen: "Archived" },
    { label: "Trash", screen: "Trash" },
    { label: "📚 Study Notes", screen: "StudyNotes" },
    { label: "Settings", screen: "Settings" },
    { label: "My Profile", screen: "Profile" },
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
          onPress={() => {
            navigation.navigate(it.screen);
            navigation.closeDrawer();
          }}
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

function HomeTabs() {
  const { theme } = useTheme();

  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        headerShown: false,
        tabBarActiveTintColor: theme.primary,
        tabBarInactiveTintColor: theme.textMuted,
        tabBarStyle: { backgroundColor: theme.background, borderTopColor: theme.border },
        tabBarIcon: ({ focused }) => {
          const map: any = { Home: "🏠", Notes: "📝", FavouritesTab: "❤️", Profile: "👤" };
          return (
            <Text style={{ fontSize: 18, opacity: focused ? 1 : 0.6 }}>
              {map[route.name] || "•"}
            </Text>
          );
        },
      })}
    >
      <Tab.Screen name="Home" component={HomeScreen} />
      <Tab.Screen name="Notes" component={AllNotesScreen} />
      <Tab.Screen name="FavouritesTab" component={() => <FilteredNotesScreen mode="favourite" />} options={{ title: "Favourites" }} />
      <Tab.Screen name="Profile" component={ProfileScreen} />
    </Tab.Navigator>
  );
}

function AppDrawer() {
  return (
    <Drawer.Navigator
      drawerContent={(props) => <CustomDrawerContent {...props} />}
      screenOptions={{ headerShown: false }}
    >
      <Drawer.Screen name="HomeTabs" component={HomeTabs} />
      <Drawer.Screen name="AllNotes" component={AllNotesScreen} options={{ title: "All Notes" }} />
      <Drawer.Screen name="FavouritesTab" component={() => <FilteredNotesScreen mode="favourite" />} options={{ title: "Favourites" }} />
      <Drawer.Screen name="Pinned" component={() => <FilteredNotesScreen mode="pinned" />} options={{ title: "Pinned Notes" }} />
      <Drawer.Screen name="Categories" component={CategoriesScreen} />
      <Drawer.Screen name="Archived" component={() => <FilteredNotesScreen mode="archived" />} options={{ title: "Archived Notes" }} />
      <Drawer.Screen name="Trash" component={() => <FilteredNotesScreen mode="trash" />} />
      <Drawer.Screen name="StudyNotes" component={StudyHomeScreen} options={{ title: "Study Notes" }} />
      <Drawer.Screen name="SubjectTopics" component={SubjectTopicsScreen} options={{ drawerItemStyle: { display: "none" }, title: "Topics" }} />
      <Drawer.Screen name="TopicNotes" component={TopicNotesScreen} options={{ drawerItemStyle: { display: "none" }, title: "Notes" }} />
      <Drawer.Screen name="StudyNoteReader" component={StudyNoteReaderScreen} options={{ drawerItemStyle: { display: "none" }, title: "Read" }} />
      <Drawer.Screen name="Settings" component={SettingsScreen} />
      <Drawer.Screen name="Profile" component={ProfileScreen} />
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
          <>
            <Stack.Screen name="AppDrawer" component={AppDrawer} />
            <Stack.Screen name="NoteEditor" component={NoteEditorScreen} options={{ headerShown: true, title: "Note", presentation: "modal" }} />
          </>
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