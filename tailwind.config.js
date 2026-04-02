/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        gold: {
          100: 'var(--gold-100)',
          300: 'var(--gold-300)',
          500: 'var(--gold-500)',
          700: 'var(--gold-700)',
          900: 'var(--gold-900)',
        },
        emerald: {
          100: 'var(--emerald-100)',
          400: 'var(--emerald-400)',
          600: 'var(--emerald-600)',
          900: 'var(--emerald-900)',
        },
        bg: {
          void: 'var(--bg-void)',
          deep: 'var(--bg-deep)',
          surface: 'var(--bg-surface)',
          card: 'var(--bg-card)',
          elevated: 'var(--bg-elevated)',
        },
        text: {
          primary: 'var(--text-primary)',
          secondary: 'var(--text-secondary)',
          muted: 'var(--text-muted)',
          gold: 'var(--text-gold)',
          emerald: 'var(--text-emerald)',
        },
        border: {
          default: 'var(--border-default)',
          gold: 'var(--border-gold)',
          emerald: 'var(--border-emerald)',
          active: 'var(--border-active)',
        }
      },
      fontFamily: {
        tajawal: ['Tajawal', 'sans-serif'],
        cairo: ['Cairo', 'sans-serif'],
        cal: ['Cal Sans', 'sans-serif'],
      },
      boxShadow: {
        'glow-gold': 'var(--glow-gold)',
        'glow-emerald': 'var(--glow-emerald)',
        'glow-gold-lg': 'var(--glow-gold-lg)',
      },
      borderRadius: {
        card: '14px',
        pill: '9999px',
        hex: '8px',
      },
      animation: {
        'shimmer': 'shimmer-reveal 1s forwards ease-in-out',
        'float': 'float-up 0.6s cubic-bezier(0.16, 1, 0.3, 1) both',
        'pulse-glow': 'pulse-glow 3s infinite ease-in-out',
        'orbit': 'orbit-ring 10s linear infinite',
        'slide-in': 'slide-in-rtl 0.6s cubic-bezier(0.16, 1, 0.3, 1) both',
        'think-1': 'ai-thinking-1 1.4s infinite',
        'think-2': 'ai-thinking-2 1.4s infinite 0.2s',
        'think-3': 'ai-thinking-3 1.4s infinite 0.4s',
      }
    },
  },
  plugins: [],
}
