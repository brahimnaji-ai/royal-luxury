import i18n from "i18next";
import { initReactI18next } from "react-i18next";

export const locales = ["fr", "en", "ar"] as const;
export type Locale = typeof locales[number];
const translations = {
  en: { title: "Drive Like Royalty", intro: "A private marketplace for luxury car rentals in Fès.", login: "Sign in", register: "Create account", email: "Email", password: "Password", logout: "Sign out", welcome: "Signed in as", error: "Request failed. Check your details and try again.", created: "Account created. You can now sign in.", language: "Language" },
  fr: { title: "Roulez comme un roi", intro: "La plateforme de location de voitures de luxe à Fès.", login: "Se connecter", register: "Créer un compte", email: "E-mail", password: "Mot de passe", logout: "Se déconnecter", welcome: "Connecté en tant que", error: "La demande a échoué. Vérifiez vos informations.", created: "Compte créé. Vous pouvez vous connecter.", language: "Langue" },
  ar: { title: "قد بأناقة ملكية", intro: "منصة لتأجير السيارات الفاخرة في فاس.", login: "تسجيل الدخول", register: "إنشاء حساب", email: "البريد الإلكتروني", password: "كلمة المرور", logout: "تسجيل الخروج", welcome: "تم تسجيل الدخول باسم", error: "تعذر تنفيذ الطلب. تحقق من بياناتك وحاول مجدداً.", created: "تم إنشاء الحساب. يمكنك تسجيل الدخول الآن.", language: "اللغة" }
};
void i18n.use(initReactI18next).init({
  resources: Object.fromEntries(Object.entries(translations).map(([key, value]) => [key, { translation: value }])),
  lng: locales.includes(localStorage.getItem("locale") as Locale) ? localStorage.getItem("locale")! : "fr",
  fallbackLng: "fr", interpolation: { escapeValue: false }
});
function applyLocale(locale: string) {
  document.documentElement.lang = locale;
  document.documentElement.dir = locale === "ar" ? "rtl" : "ltr";
  localStorage.setItem("locale", locale);
}
i18n.on("languageChanged", applyLocale);
applyLocale(i18n.language || "fr");
export function formatMad(amount: number, locale: string) {
  return new Intl.NumberFormat(locale, { style: "currency", currency: "MAD" }).format(amount);
}
export default i18n;
