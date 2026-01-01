/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // 北歐簡約風格 - 基於心理學的色彩系統

        // 主色調：平靜的森林綠（促進放鬆和信任）
        primary: {
          50: '#f0f9f4',
          100: '#dcf2e4',
          200: '#bae5cd',
          300: '#8ad1ad',
          400: '#5ab88a',
          500: '#3a9d6d',  // 主色
          600: '#2a7f57',
          700: '#236648',
          800: '#1f513b',
          900: '#1a4332',
        },

        // 輔助色：溫暖的大地色（營造舒適感）
        secondary: {
          50: '#faf8f5',
          100: '#f5f0e8',
          200: '#e8dfd0',
          300: '#d8c9b3',
          400: '#c5af91',
          500: '#b39777',  // 輔助色
          600: '#9a7f62',
          700: '#7d6750',
          800: '#675444',
          900: '#56463a',
        },

        // 中性色：柔和的灰色系（減少視覺疲勞）
        neutral: {
          50: '#fafaf9',
          100: '#f5f5f4',
          200: '#e7e5e4',
          300: '#d4d2d0',
          400: '#a8a5a1',
          500: '#78756f',
          600: '#5a5751',
          700: '#47443f',
          800: '#2f2d29',
          900: '#1c1b18',
        },

        // 功能色彩（基於心理學）
        success: {
          light: '#d1f4e0',
          DEFAULT: '#10b981',  // 綠色：成功、成長
          dark: '#059669',
        },
        warning: {
          light: '#fef3c7',
          DEFAULT: '#f59e0b',  // 橙色：警示但不過於刺激
          dark: '#d97706',
        },
        error: {
          light: '#fee2e2',
          DEFAULT: '#ef4444',  // 紅色：錯誤但柔和
          dark: '#dc2626',
        },
        info: {
          light: '#dbeafe',
          DEFAULT: '#3b82f6',  // 藍色：信息、可靠
          dark: '#2563eb',
        },

        // 北歐特色色彩（提升情緒）
        nordic: {
          sage: '#9caf88',        // 鼠尾草綠：平靜、自然
          clay: '#c9a58c',        // 陶土色：溫暖、親切
          sand: '#e8dcc4',        // 沙色：柔和、舒適
          stone: '#8b8b7a',       // 石灰色：穩重、可靠
          sky: '#b8c9d9',         // 天空藍：開闊、清新
          mist: '#d4dfe6',        // 霧灰色：寧靜、優雅
          cream: '#f7f3ed',       // 奶油色：溫馨、柔和
          charcoal: '#3d3d3d',    // 炭灰色：專業、現代
        },

        // 背景色系（營造舒適環境）
        background: {
          primary: '#ffffff',     // 純白
          secondary: '#fafaf9',   // 淺灰白
          tertiary: '#f5f5f4',    // 灰白
          warm: '#f9f7f4',        // 暖白
          cool: '#f4f7f9',        // 冷白
          cream: '#faf8f5',       // 奶油白
        },

        // 文字色彩（確保可讀性）
        text: {
          primary: '#1c1b18',     // 深灰黑
          secondary: '#47443f',   // 中灰
          tertiary: '#78756f',    // 淺灰
          muted: '#a8a5a1',       // 柔和灰
          inverse: '#ffffff',     // 反色白
        },
      },

      fontFamily: {
        sans: ['Inter', 'Noto Sans TC', '-apple-system', 'BlinkMacSystemFont', 'system-ui', 'sans-serif'],
        serif: ['Playfair Display', 'Noto Serif TC', 'Georgia', 'serif'],
        mono: ['JetBrains Mono', 'Menlo', 'Monaco', 'monospace'],
      },

      fontSize: {
        'xs': ['0.75rem', { lineHeight: '1.125rem', letterSpacing: '0.01em' }],
        'sm': ['0.875rem', { lineHeight: '1.375rem', letterSpacing: '0.01em' }],
        'base': ['1rem', { lineHeight: '1.625rem', letterSpacing: '0' }],
        'lg': ['1.125rem', { lineHeight: '1.875rem', letterSpacing: '-0.01em' }],
        'xl': ['1.25rem', { lineHeight: '2rem', letterSpacing: '-0.01em' }],
        '2xl': ['1.5rem', { lineHeight: '2.25rem', letterSpacing: '-0.02em' }],
        '3xl': ['1.875rem', { lineHeight: '2.5rem', letterSpacing: '-0.02em' }],
        '4xl': ['2.25rem', { lineHeight: '2.75rem', letterSpacing: '-0.03em' }],
        '5xl': ['3rem', { lineHeight: '3.5rem', letterSpacing: '-0.03em' }],
        '6xl': ['3.75rem', { lineHeight: '4rem', letterSpacing: '-0.04em' }],
      },

      spacing: {
        '18': '4.5rem',
        '88': '22rem',
        '112': '28rem',
        '128': '32rem',
        '144': '36rem',
      },

      borderRadius: {
        'nordic': '0.5rem',      // 柔和圓角
        'nordic-sm': '0.375rem',
        'nordic-lg': '0.75rem',
        'nordic-xl': '1rem',
      },

      boxShadow: {
        // 柔和陰影（減少視覺壓力）
        'nordic-xs': '0 1px 2px 0 rgba(0, 0, 0, 0.03)',
        'nordic-sm': '0 2px 4px 0 rgba(0, 0, 0, 0.04)',
        'nordic': '0 4px 8px 0 rgba(0, 0, 0, 0.05)',
        'nordic-md': '0 6px 16px 0 rgba(0, 0, 0, 0.06)',
        'nordic-lg': '0 10px 24px 0 rgba(0, 0, 0, 0.07)',
        'nordic-xl': '0 16px 32px 0 rgba(0, 0, 0, 0.08)',
        // 內陰影
        'nordic-inner': 'inset 0 2px 4px 0 rgba(0, 0, 0, 0.04)',
        // 發光效果（用於焦點狀態）
        'nordic-glow': '0 0 0 3px rgba(58, 157, 109, 0.1)',
      },

      animation: {
        'fade-in': 'fadeIn 0.3s ease-in-out',
        'fade-out': 'fadeOut 0.3s ease-in-out',
        'slide-up': 'slideUp 0.4s cubic-bezier(0.16, 1, 0.3, 1)',
        'slide-down': 'slideDown 0.4s cubic-bezier(0.16, 1, 0.3, 1)',
        'slide-left': 'slideLeft 0.4s cubic-bezier(0.16, 1, 0.3, 1)',
        'slide-right': 'slideRight 0.4s cubic-bezier(0.16, 1, 0.3, 1)',
        'scale-in': 'scaleIn 0.3s cubic-bezier(0.16, 1, 0.3, 1)',
        'scale-out': 'scaleOut 0.3s cubic-bezier(0.16, 1, 0.3, 1)',
        'bounce-subtle': 'bounceSubtle 0.6s ease-in-out',
      },

      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        fadeOut: {
          '0%': { opacity: '1' },
          '100%': { opacity: '0' },
        },
        slideUp: {
          '0%': { transform: 'translateY(16px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        slideDown: {
          '0%': { transform: 'translateY(-16px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        slideLeft: {
          '0%': { transform: 'translateX(16px)', opacity: '0' },
          '100%': { transform: 'translateX(0)', opacity: '1' },
        },
        slideRight: {
          '0%': { transform: 'translateX(-16px)', opacity: '0' },
          '100%': { transform: 'translateX(0)', opacity: '1' },
        },
        scaleIn: {
          '0%': { transform: 'scale(0.95)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
        scaleOut: {
          '0%': { transform: 'scale(1)', opacity: '1' },
          '100%': { transform: 'scale(0.95)', opacity: '0' },
        },
        bounceSubtle: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-4px)' },
        },
      },

      // 漸變色（用於背景和裝飾）
      backgroundImage: {
        'nordic-gradient': 'linear-gradient(135deg, #f9f7f4 0%, #f4f7f9 100%)',
        'nordic-gradient-warm': 'linear-gradient(135deg, #faf8f5 0%, #f9f7f4 100%)',
        'nordic-gradient-cool': 'linear-gradient(135deg, #f4f7f9 0%, #e8f1f5 100%)',
        'nordic-gradient-sage': 'linear-gradient(135deg, #f0f9f4 0%, #dcf2e4 100%)',
      },

      // 過渡效果
      transitionDuration: {
        '400': '400ms',
      },

      transitionTimingFunction: {
        'nordic': 'cubic-bezier(0.16, 1, 0.3, 1)',
      },
    },
  },
  plugins: [],
}
