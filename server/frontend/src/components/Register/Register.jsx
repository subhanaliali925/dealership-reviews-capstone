import React, { useState } from "react";

// Sign-up page with five inputs: Username, First Name, Last Name, Email, Password.
export default function Register() {
  const [form, setForm] = useState({
    userName: "",
    firstName: "",
    lastName: "",
    email: "",
    password: "",
  });
  const [message, setMessage] = useState("");

  const onChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    const res = await fetch("/djangoapp/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    const data = await res.json();
    setMessage(res.ok ? `Welcome, ${data.userName}` : data.error || "Registration failed");
  };

  return (
    <div className="page">
      <h1>Sign-up</h1>
      <form onSubmit={onSubmit}>
        <label>Username <input name="userName" value={form.userName} onChange={onChange} /></label><br />
        <label>First Name <input name="firstName" value={form.firstName} onChange={onChange} /></label><br />
        <label>Last Name <input name="lastName" value={form.lastName} onChange={onChange} /></label><br />
        <label>Email <input name="email" type="email" value={form.email} onChange={onChange} /></label><br />
        <label>Password <input name="password" type="password" value={form.password} onChange={onChange} /></label><br />
        <button type="submit">Register</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
}
