"use client";

import React from "react";
import { useRouter } from "next/navigation";
import SignInForm from "@/components/auth/SignInForm";

export default function SignInPage() {
  const router = useRouter();

  const handleLogin = async (email: string, password: string) => {
    try {
      const res = await fetch("http://localhost:5000/api/auth/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await res.json();

      if (!res.ok) {
        alert(data.error || "Login failed");
        return;
      }

      // Save JWT
      localStorage.setItem("token", data.token);

      // Redirect to dashboard
      router.push("/");
    } catch (err) {
      console.error(err);
      alert("Something went wrong");
    }
  };

  const SignInFormTyped = SignInForm as React.ComponentType<{
    onLogin: (email: string, password: string) => Promise<void>;
  }>;

  return (
    <div className="w-full flex justify-center items-center py-20">
      <SignInFormTyped onLogin={handleLogin} />
    </div>
  );
}
