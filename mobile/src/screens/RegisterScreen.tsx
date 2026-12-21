import React, { useState } from "react";
import { View, Text, TextInput, TouchableOpacity, StyleSheet, Alert, ScrollView } from "react-native";
import { useAuth } from "../context/AuthContext";

export default function RegisterScreen({ navigation }: any) {
  const { register } = useAuth();
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [school, setSchool] = useState("");
  const [form, setForm] = useState("");
  const [gender, setGender] = useState("");
  const [guardianPhone, setGuardianPhone] = useState("");
  const [busy, setBusy] = useState(false);

  const onSubmit = async () => {
    setBusy(true);
    try {
      await register({
        username: username.trim(),
        email: email.trim(),
        password,
        school: school.trim(),
        form: form.trim(),
        gender: gender.trim().toUpperCase().slice(0, 1),
        guardian_phone: guardianPhone.trim(),
      });
    } catch (e: any) {
      Alert.alert("Registration failed", e?.response?.data ? JSON.stringify(e.response.data) : e?.message || "Try again");
    } finally { setBusy(false); }
  };

  return (
    <ScrollView contentContainerStyle={s.container} keyboardShouldPersistTaps="handled">
      <Text style={s.title}>Create Account</Text>
      <TextInput style={s.input} placeholder="Username" value={username} onChangeText={setUsername} autoCapitalize="none" />
      <TextInput style={s.input} placeholder="Email" value={email} onChangeText={setEmail} autoCapitalize="none" keyboardType="email-address" />
      <TextInput style={s.input} placeholder="Password" value={password} onChangeText={setPassword} secureTextEntry />
      <TextInput style={s.input} placeholder="School (e.g. Musembi Secondary)" value={school} onChangeText={setSchool} />
      <TextInput style={s.input} placeholder="Form (e.g. Form 1, Form 2, Form 3, Form 4)" value={form} onChangeText={setForm} />
      <TextInput style={s.input} placeholder="Gender (M / F)" value={gender} onChangeText={setGender} />
      <TextInput style={s.input} placeholder="Parent/Guardian phone number" value={guardianPhone} onChangeText={setGuardianPhone} keyboardType="phone-pad" />

      <TouchableOpacity style={s.button} onPress={onSubmit} disabled={busy}>
        <Text style={s.buttonText}>{busy ? "Creating..." : "Register"}</Text>
      </TouchableOpacity>
      <TouchableOpacity onPress={() => navigation.navigate("Login")}>
        <Text style={s.link}>Back to Login</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const s = StyleSheet.create({
  container: { padding: 24, paddingTop: 60, backgroundColor: "#fff", flexGrow: 1 },
  title: { fontSize: 28, fontWeight: "700", marginBottom: 24, textAlign: "center" },
  input: { borderWidth: 1, borderColor: "#ddd", borderRadius: 8, padding: 14, marginBottom: 12 },
  button: { backgroundColor: "#2563eb", padding: 14, borderRadius: 8, alignItems: "center" },
  buttonText: { color: "#fff", fontWeight: "600" },
  link: { textAlign: "center", marginTop: 16, color: "#2563eb" },
});