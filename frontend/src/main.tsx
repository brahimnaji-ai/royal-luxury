import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { useTranslation } from "react-i18next";
import i18n, { locales } from "./lib/i18n";
import { api, type Profile } from "./lib/api";
import { Button } from "./components/ui/button";
import "./styles.css";

function App() {
  const { t } = useTranslation();
  const [profile, setProfile] = useState<Profile | null>(null);
  const [register, setRegister] = useState(false);
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  useEffect(() => { void api<Profile>("/users/me").then(setProfile).catch(() => {}); }, []);
  async function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const body = JSON.stringify({ email: form.get("email"), password: form.get("password") });
    setBusy(true); setMessage("");
    try {
      if (register) {
        await api("/users", { method: "POST", body });
        setRegister(false); setMessage(t("created"));
      } else {
        const result = await api<{csrf_token: string}>("/sessions", { method: "POST", body });
        sessionStorage.setItem("csrf", result.csrf_token);
        setProfile(await api<Profile>("/users/me"));
      }
    } catch { setMessage(t("error")); } finally { setBusy(false); }
  }
  async function logout() {
    try {
      await api("/sessions/current", { method: "DELETE", headers: { "X-CSRF-Token": sessionStorage.getItem("csrf") || "" } });
      sessionStorage.removeItem("csrf"); setProfile(null); setMessage("");
    } catch { setMessage(t("error")); }
  }
  return (
    <main className="min-h-screen bg-obsidian text-ivory">
      <header className="flex items-center justify-between border-b border-white/10 px-6 py-5 md:px-12">
        <span className="font-serif text-xl tracking-widest text-gold">ROYAL LUXURY</span>
        <select aria-label={t("language")} value={i18n.language} onChange={e => void i18n.changeLanguage(e.target.value)}
          className="rounded-md border border-white/20 bg-charcoal px-3 py-2 text-sm">
          {locales.map(locale => <option key={locale} value={locale}>{{fr:"Français", en:"English", ar:"العربية"}[locale]}</option>)}
        </select>
      </header>
      <section className="mx-auto grid max-w-6xl gap-12 px-6 py-16 md:grid-cols-2 md:items-center md:px-12 md:py-28">
        <div>
          <p className="mb-5 text-xs font-semibold tracking-[0.3em] text-gold">FÈS · MOROCCO</p>
          <h1 className="font-serif text-5xl leading-tight md:text-7xl">{t("title")}</h1>
          <p className="mt-6 max-w-md text-lg text-ivory/70">{t("intro")}</p>
          <div className="mt-8 h-px w-24 bg-gold" />
        </div>
        <div className="rounded-xl border border-white/10 bg-charcoal p-7 shadow-xl">
          {profile ? <div className="space-y-5">
            <p>{t("welcome")} {profile.email}</p>
            <Button onClick={() => void logout()}>{t("logout")}</Button>
          </div> : <form className="space-y-5" onSubmit={e => void submit(e)}>
            <h2 className="font-serif text-2xl">{t(register ? "register" : "login")}</h2>
            <label className="block space-y-2"><span>{t("email")}</span>
              <input name="email" type="email" autoComplete="email" required className="w-full rounded-md border border-white/20 bg-obsidian p-3" />
            </label>
            <label className="block space-y-2"><span>{t("password")}</span>
              <input name="password" type="password" minLength={12} maxLength={128} required
                autoComplete={register ? "new-password" : "current-password"} className="w-full rounded-md border border-white/20 bg-obsidian p-3" />
            </label>
            <Button type="submit" disabled={busy}>{t(register ? "register" : "login")}</Button>
            <Button type="button" variant="outline" onClick={() => { setRegister(!register); setMessage(""); }}>
              {t(register ? "login" : "register")}
            </Button>
          </form>}
          {message && <p role="status" className="mt-4 text-sm text-gold">{message}</p>}
        </div>
      </section>
    </main>
  );
}
createRoot(document.getElementById("root")!).render(<React.StrictMode><App /></React.StrictMode>);
