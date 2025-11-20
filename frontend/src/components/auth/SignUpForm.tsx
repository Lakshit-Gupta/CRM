"use client";
import React, { useState } from "react";
import Link from "next/link";
import Button from "@/components/ui/button/Button";
import { useRouter } from "next/navigation";

export default function SignUpForm() {
  const router = useRouter();

  const [fname, setFname] = useState("");
  const [lname, setLname] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  async function handleSignup(e: React.FormEvent) {
    e.preventDefault();

    const res = await fetch("http://127.0.0.1:5000/api/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });

    if (!res.ok) {
      alert("Signup failed");
      return;
    }

    const data = await res.json();

    localStorage.setItem("token", data.token);

    router.push("/"); // Go to dashboard after signup
  }

  return (
    <div className="flex flex-col flex-1 lg:w-1/2 w-full">
      <div className="w-full max-w-md sm:pt-10 mx-auto mb-5">
        <Link
          href="/signin"
          className="inline-flex items-center text-sm text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-300"
        >
          Already have an account? Sign In
        </Link>
      </div>

      <div className="flex flex-col justify-center flex-1 w-full max-w-md mx-auto">
        <h1 className="mb-5 font-semibold text-gray-800 text-title-sm dark:text-white sm:text-title-md">
          Sign Up
        </h1>

        <form onSubmit={handleSignup}>
          <div className="space-y-6">

            <div>
              <label className="text-sm text-gray-500 dark:text-gray-400">First Name</label>
              <input
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
                value={fname}
                onChange={(e) => setFname(e.target.value)}
                placeholder="Athira"
              />
            </div>

            <div>
              <label className="text-sm text-gray-500 dark:text-gray-400">Last Name</label>
              <input
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
                value={lname}
                onChange={(e) => setLname(e.target.value)}
                placeholder="Pillai"
              />
            </div>

            <div>
              <label className="text-sm text-gray-500 dark:text-gray-400">Email</label>
              <input
                type="email"
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                required
              />
            </div>

            <div>
              <label className="text-sm text-gray-500 dark:text-gray-400">Password</label>
              <input
                type="password"
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Enter your password"
                required
              />
            </div>

            <button
  type="submit"
  className="w-full py-3 rounded-lg bg-brand-500 text-white hover:bg-brand-600 transition"
>
  Create Account
</button>

          </div>
        </form>

        <p className="mt-5 text-center text-sm text-gray-600 dark:text-gray-400">
          Already registered?{" "}
          <Link href="/signin" className="text-brand-500 hover:text-brand-600">
            Sign In
          </Link>
        </p>
      </div>
    </div>
  );
}
