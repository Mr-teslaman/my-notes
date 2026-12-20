import React from "react";
import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { createDrawerNavigator } from "@react-navigation/drawer";
import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { useAuth } from "../context/AuthContext";

import LoginScreen from "../screens/LoginScreen";
import RegisterScreen from "../screens/RegisterScreen";
import HomeScreen from "../screens/HomeScreen";
import ProfileScreen from "../screens/ProfileScreen";
import PlaceholderScreen from "../screens/PlaceholderScreen";
import { colors, spacing, radius } from "../theme";

const Stack = createNativeStackNavigator();
const Drawer = createDrawerNavigator();
const Tab = createBottomTabNavigator();

function CustomDrawerContent({ navigation }: any) {
  const { user, logout } = useAuth();
  const items = [
    { label: "Dashboard", screen: "Home" },
    { label: "All Notes", screen: "AllNotes" },
    { label: "My Favourites", screen: "Favourites" },
    { label: "Pinned Notes", screen: "Pinned" },
    { label: "Categories", screen: "Categories" },
    { label: "Archived Notes", screen: "Archived" },
    { label: "Trash", screen: "Trash" },
    { label: "Settings", screen: "Settings" },
    { label: "My Profile", screen: "Profile" },
  ];

  return (
    <View style={{ flex: 1, backgroundColor: colors.background }}>
      <View style={ds.header}>
        <Text style={ds.username}>{user?.username}</Text>
        <Text style={ds.email}>{user?.email || "No email"}</Text>
      </View>
      {items.map((it) => (
        <TouchableOpacity key={it.screen} style={ds.item} onPress={() => navigation.navigate(it.screen)}>
          <Text style={ds.itemText}>{it.label}</Text>
        </TouchableOpacity>
      ))}
      <TouchableOpacity style={ds.logout} onPress={logout}>
        <Text style={ds.logoutText}>Log Out</Text>
      </TouchableOpacity>
    </View>
  );
}

function HomeTabs() {
  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        headerShown: false,
        tabBarActiveTintColor: colors.primary,
        tabBarInactiveTintColor: colors.textMuted,
        tabBarStyle: { backgroundColor: colors.background, borderTopColor: colors.border },
        tabBarIcon: ({ focused }) => {
          const map: any = { Home: "🏠", Notes: "📝", Favourites: "❤️", Profile: "👤" };
          return <Text style={{ fontSize: 18, opacity: focused ? 1 : 0.6 }}>{map[route.name] || "•"}</Text>;
        },
      })}
    >
      <Tab.Screen name="Home" component={HomeScreen} />
      <Tab.Screen name="Notes" component={PlaceholderScreen} initialParams={{ title: "All Notes" }} />
      <Tab.Screen name="Favourites" component={PlaceholderScreen} initialParams={{ title: "Favourites" }} />
      <Tab.Screen name="Profile" component={ProfileScreen} />
    </Tab.Navigator>
  );
}

function AppDrawer() {
  return (
    <Drawer.Navigator drawerContent={(props) => <CustomDrawerContent {...props} />} screenOptions={{ headerShown: false }}>
      <Drawer.Screen name="HomeTabs" component={HomeTabs} />
      <Drawer.Screen name="AllNotes" component={PlaceholderScreen} initialParams={{ title: "All Notes" }} />
      <Drawer.Screen name="Favourites" component={PlaceholderScreen} initialParams={{ title: "Favourites" }} />
      <Drawer.Screen name="Pinned" component={PlaceholderScreen} initialParams={{ title: "Pinned Notes" }} />
      <Drawer.Screen name="Categories" component={PlaceholderScreen} initialParams={{ title: "Categories" }} />
      <Drawer.Screen name="Archived" component={PlaceholderScreen} initialParams={{ title: "Archived Notes" }} />
      <Drawer.Screen name="Trash" component={PlaceholderScreen} initialParams={{ title: "Trash" }} />
      <Drawer.Screen name="Settings" component={PlaceholderScreen} initialParams={{ title: "Settings" }} />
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
  header: { padding: spacing.xl, borderBottomWidth: 1, borderBottomColor: colors.border, backgroundColor: colors.primary },
  username: { color: "#fff", fontSize: 18, fontWeight: "700" },
  email: { color: "#e0e7ff", fontSize: 12, marginTop: 2 },
  item: { paddingVertical: spacing.md, paddingHorizontal: spacing.xl },
  itemText: { fontSize: 15, color: colors.text },
  logout: { marginTop: "auto", padding: spacing.xl },
  logoutText: { color: colors.danger, fontWeight: "700" },
});