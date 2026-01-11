"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { AuthClient } from "@/services/auth_client";

export default function HomePage() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    setIsAuthenticated(AuthClient.isAuthenticated());
  }, []);

  return (
    <div className="min-h-screen bg-white">
      {/* Navigation */}
      <nav style={{ background: "white", borderBottom: "1px solid #e5e7eb" }}>
        <div style={{ maxWidth: "1280px", margin: "0 auto", padding: "0 1.5rem" }}>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", height: "64px" }}>
            {/* Logo */}
            <Link href="/" style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
              <div style={{ width: "36px", height: "36px", borderRadius: "8px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <span style={{ fontSize: "1.25rem", fontWeight: "700", color: "#111827" }}>TaskFlow</span>
            </Link>

            {/* Desktop Navigation */}
            <div style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
              <Link href="/about" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", textDecoration: "none", transition: "all 0.15s" }}>
                About
              </Link>
              {isAuthenticated ? (
                <Link href="/dashboard" style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.625rem 1.25rem", fontSize: "0.875rem", fontWeight: "500", borderRadius: "8px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", color: "white", textDecoration: "none", boxShadow: "0 2px 4px rgba(124, 58, 237, 0.3)" }}>
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6z" />
                  </svg>
                  Dashboard
                </Link>
              ) : (
                <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginLeft: "0.5rem" }}>
                  <Link href="/login" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", textDecoration: "none" }}>
                    Sign In
                  </Link>
                  <Link href="/signup" style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.625rem 1.25rem", fontSize: "0.875rem", fontWeight: "500", borderRadius: "8px", background: "#7c3aed", color: "white", textDecoration: "none", transition: "background 0.15s" }}>
                    Get Started
                  </Link>
                </div>
              )}
            </div>

            {/* Mobile Menu Button */}
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              style={{ display: "none", padding: "0.5rem", borderRadius: "8px", color: "#6b7280" }}
              className="mobile-menu-btn"
            >
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                {mobileMenuOpen ? (
                  <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" d="M4 6h16M4 12h16M4 18h16" />
                )}
              </svg>
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section style={{ padding: "5rem 1.5rem", background: "#f9fafb" }}>
        <div style={{ maxWidth: "800px", margin: "0 auto", textAlign: "center" }}>
          {/* Badge */}
          <div style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.375rem 1rem", background: "#ede9fe", borderRadius: "9999px", marginBottom: "1.5rem" }}>
            <span style={{ width: "8px", height: "8px", background: "#22c55e", borderRadius: "50%" }}></span>
            <span style={{ fontSize: "0.875rem", fontWeight: "500", color: "#6d28d9" }}>Simple & Fast Task Management</span>
          </div>

          {/* Headline */}
          <h1 style={{ fontSize: "2.5rem", fontWeight: "800", color: "#111827", lineHeight: "1.2", marginBottom: "1.25rem" }}>
            Get more done, <span style={{ color: "#7c3aed" }}>one task at a time</span>
          </h1>

          {/* Subheadline */}
          <p style={{ fontSize: "1.125rem", color: "#6b7280", marginBottom: "2rem", maxWidth: "600px", margin: "0 auto 2rem" }}>
            A simple, fast, and secure way to manage your daily tasks. Stay organized and never miss an important deadline.
          </p>

          {/* CTA Buttons */}
          <div style={{ display: "flex", gap: "1rem", justifyContent: "center", flexWrap: "wrap" }}>
            <Link
              href="/signup"
              style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.875rem 1.75rem", fontSize: "1rem", fontWeight: "600", borderRadius: "8px", background: "#7c3aed", color: "white", textDecoration: "none" }}
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path strokeLinecap="round" strokeLinejoin="round" d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z" />
              </svg>
              Create Free Account
            </Link>
            <Link
              href="/about"
              style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.875rem 1.75rem", fontSize: "1rem", fontWeight: "600", borderRadius: "8px", background: "white", color: "#374151", border: "1px solid #e5e7eb", textDecoration: "none" }}
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path strokeLinecap="round" strokeLinejoin="round" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              Learn More
            </Link>
          </div>

          {/* Stats */}
          <div style={{ display: "flex", justifyContent: "center", gap: "3rem", marginTop: "3rem", paddingTop: "2rem", borderTop: "1px solid #e5e7eb" }}>
            <div style={{ textAlign: "center" }}>
              <div style={{ fontSize: "1.75rem", fontWeight: "700", color: "#111827" }}>10K+</div>
              <div style={{ fontSize: "0.875rem", color: "#6b7280" }}>Users</div>
            </div>
            <div style={{ textAlign: "center" }}>
              <div style={{ fontSize: "1.75rem", fontWeight: "700", color: "#111827" }}>50K+</div>
              <div style={{ fontSize: "0.875rem", color: "#6b7280" }}>Tasks Created</div>
            </div>
            <div style={{ textAlign: "center" }}>
              <div style={{ fontSize: "1.75rem", fontWeight: "700", color: "#111827" }}>99%</div>
              <div style={{ fontSize: "0.875rem", color: "#6b7280" }}>Satisfaction</div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section style={{ padding: "5rem 1.5rem" }}>
        <div style={{ maxWidth: "1200px", margin: "0 auto" }}>
          {/* Section Header */}
          <div style={{ maxWidth: "600px", margin: "0 auto 3rem", textAlign: "center" }}>
            <h2 style={{ fontSize: "1.75rem", fontWeight: "700", color: "#111827", marginBottom: "1rem" }}>
              All the tools you need
            </h2>
            <p style={{ fontSize: "1rem", color: "#6b7280" }}>
              Powerful features to help you stay on top of your tasks and boost your productivity.
            </p>
          </div>

          {/* Features Grid */}
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: "1.5rem" }}>
            {/* Add Tasks */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#ede9fe", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#7c3aed" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Add Tasks</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Create new tasks quickly with titles and detailed descriptions.
              </p>
            </div>

            {/* Update Tasks */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#dbeafe", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#2563eb" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Update Tasks</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Modify task details anytime as priorities change throughout your day.
              </p>
            </div>

            {/* Delete Tasks */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#fee2e2", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#dc2626" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Delete Tasks</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Remove completed or unwanted tasks to keep your list clean and focused.
              </p>
            </div>

            {/* Mark Complete */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#dcfce7", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#16a34a" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Mark Complete</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Track your progress by marking tasks as complete with a single click.
              </p>
            </div>

            {/* View Details */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#fef3c7", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#d97706" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                  <path strokeLinecap="round" strokeLinejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>View Details</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Click on any task to view its full details and completion status.
              </p>
            </div>

            {/* Secure */}
            <div style={{ background: "white", borderRadius: "12px", padding: "1.5rem", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "48px", height: "48px", borderRadius: "10px", background: "#e0e7ff", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1rem" }}>
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#4f46e5" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Secure & Private</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Your data is protected with secure authentication. Only you can access your tasks.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section style={{ padding: "5rem 1.5rem", background: "#f9fafb" }}>
        <div style={{ maxWidth: "1000px", margin: "0 auto" }}>
          <div style={{ maxWidth: "500px", margin: "0 auto 3rem", textAlign: "center" }}>
            <h2 style={{ fontSize: "1.75rem", fontWeight: "700", color: "#111827", marginBottom: "1rem" }}>
              How it works
            </h2>
            <p style={{ fontSize: "1rem", color: "#6b7280" }}>
              Get started with TaskFlow in just three simple steps.
            </p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(250px, 1fr))", gap: "2rem" }}>
            {/* Step 1 */}
            <div style={{ textAlign: "center" }}>
              <div style={{ width: "64px", height: "64px", borderRadius: "16px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", color: "white", fontSize: "1.5rem", fontWeight: "700", display: "flex", alignItems: "center", justifyContent: "center", margin: "0 auto 1rem" }}>
                1
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Create Account</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Sign up with your email and create a secure password.
              </p>
            </div>

            {/* Step 2 */}
            <div style={{ textAlign: "center" }}>
              <div style={{ width: "64px", height: "64px", borderRadius: "16px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", color: "white", fontSize: "1.5rem", fontWeight: "700", display: "flex", alignItems: "center", justifyContent: "center", margin: "0 auto 1rem" }}>
                2
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Add Tasks</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Start adding tasks with titles and optional descriptions.
              </p>
            </div>

            {/* Step 3 */}
            <div style={{ textAlign: "center" }}>
              <div style={{ width: "64px", height: "64px", borderRadius: "16px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", color: "white", fontSize: "1.5rem", fontWeight: "700", display: "flex", alignItems: "center", justifyContent: "center", margin: "0 auto 1rem" }}>
                3
              </div>
              <h3 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>Stay Organized</h3>
              <p style={{ fontSize: "0.875rem", color: "#6b7280", lineHeight: "1.6" }}>
                Manage, complete, and track your progress as you achieve your goals.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section style={{ padding: "5rem 1.5rem", background: "#111827" }}>
        <div style={{ maxWidth: "600px", margin: "0 auto", textAlign: "center" }}>
          <h2 style={{ fontSize: "1.75rem", fontWeight: "700", color: "white", marginBottom: "1rem" }}>
            Ready to get started?
          </h2>
          <p style={{ fontSize: "1rem", color: "#9ca3af", marginBottom: "2rem" }}>
            Join thousands of users who have improved their task management with TaskFlow.
          </p>
          <div style={{ display: "flex", gap: "1rem", justifyContent: "center", flexWrap: "wrap" }}>
            <Link
              href="/signup"
              style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.875rem 1.75rem", fontSize: "1rem", fontWeight: "600", borderRadius: "8px", background: "white", color: "#111827", textDecoration: "none" }}
            >
              Create Free Account
            </Link>
            <Link
              href="/login"
              style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.875rem 1.75rem", fontSize: "1rem", fontWeight: "600", borderRadius: "8px", background: "transparent", color: "white", border: "1px solid #374151", textDecoration: "none" }}
            >
              Sign In
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer style={{ background: "#f9fafb", padding: "3rem 1.5rem", borderTop: "1px solid #e5e7eb" }}>
        <div style={{ maxWidth: "1200px", margin: "0 auto" }}>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "2rem" }}>
            {/* Brand */}
            <div>
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "1rem" }}>
                <div style={{ width: "32px", height: "32px", borderRadius: "8px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <span style={{ fontSize: "1.125rem", fontWeight: "700", color: "#111827" }}>TaskFlow</span>
              </div>
              <p style={{ fontSize: "0.875rem", color: "#6b7280" }}>
                A simple, fast, and secure task management application.
              </p>
            </div>

            {/* Quick Links */}
            <div>
              <h4 style={{ fontSize: "0.875rem", fontWeight: "600", color: "#111827", marginBottom: "0.75rem" }}>Quick Links</h4>
              <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                <li><Link href="/" style={{ fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>Home</Link></li>
                <li><Link href="/about" style={{ fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>About</Link></li>
                <li><Link href="/login" style={{ fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>Sign In</Link></li>
                <li><Link href="/signup" style={{ fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>Sign Up</Link></li>
              </ul>
            </div>

            {/* Features */}
            <div>
              <h4 style={{ fontSize: "0.875rem", fontWeight: "600", color: "#111827", marginBottom: "0.75rem" }}>Features</h4>
              <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Add Tasks</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Update Tasks</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Delete Tasks</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Mark Complete</li>
              </ul>
            </div>

            {/* Technology */}
            <div>
              <h4 style={{ fontSize: "0.875rem", fontWeight: "600", color: "#111827", marginBottom: "0.75rem" }}>Built With</h4>
              <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Next.js</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>FastAPI</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>PostgreSQL</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>JWT Auth</li>
              </ul>
            </div>
          </div>

          {/* Bottom Bar */}
          <div style={{ marginTop: "2.5rem", paddingTop: "1.5rem", borderTop: "1px solid #e5e7eb", textAlign: "center" }}>
            <p style={{ fontSize: "0.875rem", color: "#6b7280" }}>
              &copy; {new Date().getFullYear()} TaskFlow. All rights reserved.
            </p>
          </div>
        </div>
      </footer>

      {/* Mobile Menu Styles */}
      <style>{`
        @media (max-width: 767px) {
          .mobile-menu-btn {
            display: block !important;
          }
        }
      `}</style>
    </div>
  );
}
