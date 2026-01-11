"use client";

import Link from "next/link";
import { useState } from "react";

export default function AboutPage() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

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
              <Link href="/" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", textDecoration: "none" }}>
                Home
              </Link>
              <Link href="/about" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#7c3aed", background: "#f5f3ff", textDecoration: "none" }}>
                About
              </Link>
              <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginLeft: "0.5rem" }}>
                <Link href="/login" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", textDecoration: "none" }}>
                  Sign In
                </Link>
                <Link href="/signup" style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.625rem 1.25rem", fontSize: "0.875rem", fontWeight: "500", borderRadius: "8px", background: "#7c3aed", color: "white", textDecoration: "none", transition: "background 0.15s" }}>
                  Get Started
                </Link>
              </div>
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

          {/* Mobile Navigation */}
          {mobileMenuOpen && (
            <div style={{ padding: "1rem 0", borderTop: "1px solid #f3f4f6" }}>
              <div style={{ display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                <Link href="/" style={{ padding: "0.5rem", fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>
                  Home
                </Link>
                <Link href="/about" style={{ padding: "0.5rem", fontSize: "0.875rem", color: "#7c3aed", fontWeight: "500", textDecoration: "none" }}>
                  About
                </Link>
                <Link href="/login" style={{ padding: "0.5rem", fontSize: "0.875rem", color: "#6b7280", textDecoration: "none" }}>
                  Sign In
                </Link>
                <Link href="/signup" style={{ padding: "0.75rem", borderRadius: "8px", background: "#7c3aed", color: "white", textAlign: "center", textDecoration: "none", fontWeight: "500" }}>
                  Get Started
                </Link>
              </div>
            </div>
          )}
        </div>
      </nav>

      {/* Hero Section */}
      <section style={{ padding: "5rem 1.5rem", background: "#f9fafb" }}>
        <div style={{ maxWidth: "800px", margin: "0 auto", textAlign: "center" }}>
          {/* Badge */}
          <div style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.375rem 1rem", background: "#ede9fe", borderRadius: "9999px", marginBottom: "1.5rem" }}>
            <span style={{ fontSize: "0.875rem", fontWeight: "500", color: "#6d28d9" }}>About TaskFlow</span>
          </div>

          <h1 style={{ fontSize: "2.5rem", fontWeight: "800", color: "#111827", lineHeight: "1.2", marginBottom: "1.5rem" }}>
            Simplify Your <span style={{ color: "#7c3aed" }}>Task Management</span>
          </h1>
          <p style={{ fontSize: "1.125rem", color: "#6b7280", maxWidth: "600px", margin: "0 auto" }}>
            TaskFlow is a modern, secure, and intuitive task management application designed to help you stay organized and productive in your daily life.
          </p>
        </div>
      </section>

      {/* Problem & Solution Section */}
      <section style={{ padding: "5rem 1.5rem" }}>
        <div style={{ maxWidth: "1200px", margin: "0 auto" }}>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))", gap: "3rem" }}>
            {/* Problem */}
            <div style={{ background: "white", padding: "2rem", borderRadius: "16px", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "56px", height: "56px", borderRadius: "12px", background: "#fee2e2", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1.5rem" }}>
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#dc2626" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.5rem", fontWeight: "700", color: "#111827", marginBottom: "1rem" }}>The Problem</h3>
              <p style={{ color: "#4b5563", lineHeight: "1.7", marginBottom: "1rem" }}>
                In today&apos;s fast-paced world, staying organized can feel overwhelming. We juggle work tasks, personal commitments, and deadlines—all while trying to maintain balance.
              </p>
              <p style={{ color: "#4b5563", lineHeight: "1.7" }}>
                Traditional to-do lists often fall short, leaving us stressed and scattered. Missing important deadlines and forgetting crucial tasks are all too common problems.
              </p>
            </div>

            {/* Solution */}
            <div style={{ background: "white", padding: "2rem", borderRadius: "16px", border: "1px solid #e5e7eb" }}>
              <div style={{ width: "56px", height: "56px", borderRadius: "12px", background: "#dcfce7", display: "flex", alignItems: "center", justifyContent: "center", marginBottom: "1.5rem" }}>
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#16a34a" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h3 style={{ fontSize: "1.5rem", fontWeight: "700", color: "#111827", marginBottom: "1rem" }}>The Solution</h3>
              <p style={{ color: "#4b5563", lineHeight: "1.7", marginBottom: "1rem" }}>
                TaskFlow combines clean design with robust functionality to create an experience that feels natural and intuitive. We focus on what matters most—getting things done.
              </p>
              <p style={{ color: "#4b5563", lineHeight: "1.7" }}>
                With features like secure authentication, easy task management, and progress tracking, TaskFlow gives you the tools you need to take control of your productivity.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Features Grid - Simplified */}
      <section style={{ padding: "5rem 1.5rem", background: "#f9fafb" }}>
        <div style={{ maxWidth: "1200px", margin: "0 auto" }}>
          <div style={{ textAlign: "center", marginBottom: "4rem" }}>
            <h2 style={{ fontSize: "2rem", fontWeight: "700", color: "#111827", marginBottom: "1rem" }}>
               Built for Productivity
            </h2>
            <p style={{ color: "#6b7280" }}>Everything you need to manage your tasks effectively.</p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: "2rem" }}>
            {[
              { title: "Add Tasks", icon: "M12 6v6m0 0v6m0-6h6m-6 0H6", color: "#7c3aed", bg: "#ede9fe" },
              { title: "Update Tasks", icon: "M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z", color: "#2563eb", bg: "#dbeafe" },
              { title: "Delete Tasks", icon: "M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16", color: "#dc2626", bg: "#fee2e2" },
              { title: "Mark Complete", icon: "M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z", color: "#16a34a", bg: "#dcfce7" },
              { title: "View Details", icon: "M15 12a3 3 0 11-6 0 3 3 0 016 0z", color: "#d97706", bg: "#fef3c7" },
              { title: "Secure", icon: "M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z", color: "#4f46e5", bg: "#e0e7ff" }
            ].map((feature, i) => (
              <div key={i} style={{ background: "white", padding: "1.5rem", borderRadius: "12px", border: "1px solid #e5e7eb", display: "flex", alignItems: "center", gap: "1rem" }}>
                <div style={{ width: "40px", height: "40px", borderRadius: "8px", background: feature.bg, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={feature.color} strokeWidth="2">
                    <path strokeLinecap="round" strokeLinejoin="round" d={feature.icon} />
                  </svg>
                </div>
                <span style={{ fontWeight: "600", color: "#111827" }}>{feature.title}</span>
              </div>
            ))}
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
                A modern task management application.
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

            {/* Technology */}
            <div>
              <h4 style={{ fontSize: "0.875rem", fontWeight: "600", color: "#111827", marginBottom: "0.75rem" }}>Technology</h4>
              <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>Next.js</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>FastAPI</li>
                <li style={{ fontSize: "0.875rem", color: "#6b7280" }}>PostgreSQL</li>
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
