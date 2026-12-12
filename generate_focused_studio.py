# -*- coding: utf-8 -*-
"""
generate_focused_studio.py - Generates the streamlined, dedicated AI Voice Recording Studio.
Focuses 100% on:
- Sentence-by-sentence microphone recording with live voice playback
- 100% Keyless AI: Zero API keys required (no Beekone key needed)
- Instant Native Sample Audio: 50 pre-generated MP3 samples ready to play immediately (<10ms)
- Multi-speed playback control (0.75x slow, 1.0x normal, 1.25x fast) on each sentence & globally
- Instant AI Pronunciation Evaluation (Phonetic Minimal Pairs & word-by-word analysis)
- Smart Dual-Mode Audio Splicer:
  * Server-side: FFmpeg smart filters (denoiser, VAD, loudnorm) when running locally on Python server
  * Client-side: 100% In-Browser Web Audio API Splicer & WAV Encoder (works on Vercel, static hosting, offline with zero server dependencies)
- Smart AI Audio Processing (Smart VAD silence trimming, FFT Denoiser, broadcast normalization)
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_FILE = os.path.join(BASE_DIR, "audio_scripts_data.json")
EXAM_FILE = os.path.join(BASE_DIR, "exam_data.json")

def load_json_raw(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return "{}"

SCRIPTS_JSON_DATA = load_json_raw(SCRIPTS_FILE)
EXAM_JSON_DATA = load_json_raw(EXAM_FILE)

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="vi" class="h-full">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Bit1 Voice Studio – Phòng Thu Luyện Âm Chuẩn Bản Ngữ</title>
  
  <!-- Inter & JetBrains Mono Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
  
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Lucide Icons CDN -->
  <script src="https://unpkg.com/lucide@latest"></script>

  <!-- Tailwind Configuration (Midnight Blue Enterprise Palette) -->
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            primary: {
              DEFAULT: '#101D35',
              hover: '#172B4D',
              light: '#1E3A8A'
            },
            accent: {
              DEFAULT: '#38BDF8',
              blue: '#1D4ED8',
              sky: '#0EA5E9'
            },
            surface: {
              bg: '#F5F7FA',
              card: '#FFFFFF',
              subtle: '#F8FAFC',
              border: '#E5EAF1'
            },
            status: {
              success: '#16A36A',
              warning: '#E9A23B',
              danger: '#DC4545'
            }
          },
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace']
          }
        }
      }
    }
  </script>

  <style>
    body {
      font-family: 'Inter', system-ui, sans-serif;
      -webkit-font-smoothing: antialiased;
    }
    .recording-pulse {
      animation: pulse-ring 1.5s cubic-bezier(0.215, 0.61, 0.355, 1) infinite;
    }
    @keyframes pulse-ring {
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(220, 69, 69, 0.7); }
      70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(220, 69, 69, 0); }
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(220, 69, 69, 0); }
    }
    .playing-pulse {
      animation: playing-ring 1.2s ease-in-out infinite;
    }
    @keyframes playing-ring {
      0%, 100% { transform: scale(1); border-color: #1D4ED8; }
      50% { transform: scale(1.03); border-color: #38BDF8; box-shadow: 0 0 12px rgba(56, 189, 248, 0.4); }
    }
    .word-chip {
      display: inline-flex;
      align-items: center;
      gap: 0.25rem;
      padding: 0.25rem 0.5rem;
      border-radius: 0.5rem;
      font-size: 0.75rem;
      font-weight: 600;
      border-width: 1px;
    }
  </style>
</head>
<body class="min-h-full flex flex-col bg-[#F5F7FA] text-[#172033]">

  <!-- ============================================== -->
  <!-- TOP APP HEADER                                 -->
  <!-- ============================================== -->
  <header class="bg-[#101D35] text-white border-b border-[#1A2D4F] shadow-sm sticky top-0 z-30">
    <div class="max-w-6xl mx-auto px-4 py-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      
      <!-- Brand & Title -->
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-[#1D4ED8] to-[#38BDF8] flex items-center justify-center shadow-md shrink-0">
          <i data-lucide="mic" class="w-5 h-5 text-white"></i>
        </div>
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <h1 class="font-bold text-base tracking-tight text-white">Bit1 Voice Studio</h1>
            <span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-[#1D4ED8] text-[#BFDBFE]">Phòng Thu Luyện Âm Chuyên Biệt</span>
            <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-[#16A36A]/20 text-[#4ADE80] border border-[#16A36A]/40">Cổng 5180</span>
          </div>
          <p class="text-xs text-[#94A3B8] mt-0.5">Mẫu giọng bản xứ lưu sẵn • Nghe tùy chỉnh tốc độ • Ghép nối trực tiếp trên trình duyệt</p>
        </div>
      </div>

      <!-- Header Actions: Author Info & Status Pill -->
      <div class="flex items-center gap-2.5 flex-wrap self-end sm:self-auto">
        <!-- Thông tin tác giả & Zalo -->
        <a href="https://zalo.me/0352911750" target="_blank" rel="noopener noreferrer" title="Bấm để nhắn tin Zalo với Trần Đức Tình" class="flex items-center gap-2 px-3 py-1.5 rounded-xl border border-[#2563EB]/40 bg-[#172B4D] hover:bg-[#1D4ED8]/30 text-xs font-semibold text-white shadow-sm transition-all group">
          <div class="w-6 h-6 rounded-full bg-[#0068FF] flex items-center justify-center text-white text-[10px] font-black group-hover:scale-105 transition-transform">
            Z
          </div>
          <div class="text-left leading-tight">
            <div class="text-[11px] font-bold text-white flex items-center gap-1">
              <span>Trần Đức Tình</span>
              <span class="w-1.5 h-1.5 rounded-full bg-[#4ADE80]"></span>
            </div>
            <div class="text-[10px] text-[#38BDF8] font-mono">Zalo: 0352911750</div>
          </div>
        </a>

        <div class="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-xl border border-[#A6F4C5] bg-[#ECFDF3] text-xs font-semibold text-[#16A36A] shadow-sm">
          <span class="w-2 h-2 rounded-full bg-[#16A36A] animate-pulse"></span>
          <span>Web Audio Engine</span>
        </div>
      </div>

    </div>
  </header>

  <!-- ============================================== -->
  <!-- MAIN STUDIO WORKSPACE                          -->
  <!-- ============================================== -->
  <main class="flex-1 max-w-6xl w-full mx-auto p-4 sm:p-6 space-y-6">

    <!-- TOP MODE SWITCHER: LUYỆN ÂM CƠ BẢN vs BÀI TẬP AUDIO 1-5 -->
    <div class="bg-white border border-[#E5EAF1] rounded-2xl p-2 shadow-sm flex flex-col sm:flex-row gap-2">
      <button onclick="switchAppMode('exam')" id="nav-mode-exam" class="flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#101D35] text-white shadow-sm flex items-center justify-center gap-2 transition-all">
        <i data-lucide="graduation-cap" class="w-4 h-4 text-[#38BDF8]"></i>
        <span>Luyện Âm Cơ Bản (6 Bộ Đề • 3 Part)</span>
      </button>
      <button onclick="switchAppMode('audio')" id="nav-mode-audio" class="flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#F8FAFC] text-[#475569] hover:text-[#101D35] hover:bg-[#F1F5F9] flex items-center justify-center gap-2 transition-all">
        <i data-lucide="headphones" class="w-4 h-4 text-[#1D4ED8]"></i>
        <span>Bài Tập Audio (Audio 1 – 5)</span>
      </button>
    </div>

    <!-- ============================================== -->
    <!-- WORKSPACE A: ÔN THI CUỐI KÌ (6 BỘ ĐỀ x 3 PART) -->
    <!-- ============================================== -->
    <section id="exam-workspace" class="space-y-6">
      <div class="bg-white border border-[#E5EAF1] rounded-2xl p-5 sm:p-6 shadow-sm space-y-5">
        <!-- Hàng 1: Chọn Bộ Đề 1-6 -->
        <div>
          <div class="flex items-center justify-between flex-wrap gap-2 mb-2.5">
            <label class="text-xs font-bold text-[#172033] uppercase tracking-wider flex items-center gap-1.5">
              <i data-lucide="layers" class="w-3.5 h-3.5 text-[#1D4ED8]"></i> 1. Chọn Bộ Đề Luyện Âm Cơ Bản (Đã lọc trùng lặp):
            </label>
            <span id="exam-source-badge" class="text-xs font-semibold text-[#1D4ED8] bg-[#EFF6FF] px-2.5 py-0.5 rounded-md border border-[#BFDBFE]">
              Đề 01 &amp; Đề 05 (đã lọc trùng)
            </span>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2" id="exam-sets-list">
            <!-- Rendered by JS -->
          </div>
        </div>

        <!-- Hàng 2: Chọn 3 Part nhỏ -->
        <div class="pt-4 border-t border-[#E5EAF1] flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="flex items-center gap-2 flex-wrap">
            <label class="text-xs font-bold text-[#172033] uppercase tracking-wider shrink-0 mr-1">2. Chọn Part:</label>
            <button onclick="selectExamPart(1)" id="tab-exam-part-1" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] text-white shadow-sm transition-all">
              Part 1: Cặp Âm (Minimal Pairs)
            </button>
            <button onclick="selectExamPart(2)" id="tab-exam-part-2" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] transition-all">
              Part 2: Từ Vựng &amp; Trọng Âm
            </button>
            <button onclick="selectExamPart(3)" id="tab-exam-part-3" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] transition-all">
              Part 3: Hội Thoại
            </button>
          </div>

          <!-- Tiến độ & Điểm TB Part -->
          <div class="flex items-center gap-3 bg-[#F8FAFC] border border-[#E5EAF1] px-3.5 py-2 rounded-xl flex-wrap">
            <span class="text-xs font-semibold text-[#667085]">Tiến độ:</span>
            <span id="exam-progress-text" class="text-xs font-bold font-mono text-[#172033]">0 / 10</span>
            <span class="text-[#CBD5E1]">|</span>
            <span class="text-xs font-semibold text-[#667085]">Điểm TB:</span>
            <span id="exam-avg-score" class="text-xs font-extrabold font-mono text-[#16A36A]">--</span>
          </div>
        </div>

        <!-- Hàng 3: Tốc độ đọc mẫu -->
        <div class="pt-4 border-t border-[#E5EAF1] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div class="flex items-center gap-2.5 flex-wrap">
            <label class="text-xs font-bold text-[#172033] uppercase tracking-wider flex items-center gap-1.5 shrink-0">
              <i data-lucide="gauge" class="w-3.5 h-3.5 text-[#1D4ED8]"></i> 3. Tốc độ đọc mẫu:
            </label>
            <div class="inline-flex rounded-xl border border-[#CBD5E1] bg-[#F1F5F9] p-1 gap-1">
              <button onclick="setGlobalSpeed(0.5)" id="exam-btn-speed-0.5" class="px-3 py-1.5 rounded-lg text-xs font-bold text-[#475569] hover:text-[#101D35] hover:bg-white transition-all">🐌 0.5x</button>
              <button onclick="setGlobalSpeed(0.75)" id="exam-btn-speed-0.75" class="px-3 py-1.5 rounded-lg text-xs font-bold text-[#475569] hover:text-[#101D35] hover:bg-white transition-all">🐢 0.75x</button>
              <button onclick="setGlobalSpeed(1.0)" id="exam-btn-speed-1.0" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-[#1D4ED8] text-white shadow-xs transition-all">🎯 1.0x</button>
            </div>
          </div>
          <button onclick="mergeExamPart3()" id="btn-merge-exam-p3" class="hidden px-4 py-2 rounded-xl bg-gradient-to-r from-[#101D35] to-[#1D4ED8] text-white text-xs font-bold shadow-sm hover:shadow-md flex items-center gap-2 transition-all">
            <i data-lucide="scissors" class="w-3.5 h-3.5"></i>
            <span>Ghép Cả Đoạn Hội Thoại Part 3</span>
          </button>
        </div>
      </div>

      <!-- Khung kết quả ghép Part 3 -->
      <div id="exam-merged-card" class="hidden bg-[#F0FDF4] border-2 border-[#16A36A] rounded-2xl p-5 shadow-sm space-y-3">
        <div class="flex items-center justify-between flex-wrap gap-3">
          <div class="text-sm font-bold text-[#172033]" id="exam-merged-title">Đã ghép xong Part 3!</div>
          <a id="exam-merged-dl" href="#" download class="px-4 py-2 rounded-xl bg-[#16A36A] text-white text-xs font-bold flex items-center gap-1.5">
            <i data-lucide="download" class="w-3.5 h-3.5"></i> Tải Audio Part 3
          </a>
        </div>
        <audio id="exam-merged-player" controls class="w-full h-10 rounded-lg"></audio>
      </div>

      <!-- Danh sách thẻ luyện tập Ôn Thi -->
      <div id="exam-items-container" class="space-y-3.5"></div>
    </section>

    <!-- ============================================== -->
    <!-- WORKSPACE B: BÀI TẬP AUDIO 1 - 5               -->
    <!-- ============================================== -->
    <section id="audio-workspace" class="hidden space-y-6">

    <!-- 1. STUDIO CONTROL PANEL (Chọn Bài, Vai Thoại, Tốc Độ & Cắt Ghép AI) -->
    <div class="bg-white border border-[#E5EAF1] rounded-2xl p-5 sm:p-6 shadow-sm space-y-5">
      
      <!-- Hàng 1: Chọn Bài Học (Audio 1 -> Audio 5) -->
      <div>
        <div class="flex items-center justify-between mb-2">
          <label class="text-xs font-bold text-[#172033] uppercase tracking-wider flex items-center gap-1.5">
            <i data-lucide="book-open" class="w-3.5 h-3.5 text-[#1D4ED8]"></i> 1. Chọn Bài Luyện Âm (Audio 1 – 5):
          </label>
          <span id="current-focus-pairs-label" class="text-xs font-semibold text-[#1D4ED8] bg-[#EFF6FF] px-2.5 py-0.5 rounded-md border border-[#BFDBFE]">
            Cặp âm: peel /iː/ vs pill /ɪ/ • leave vs live
          </span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-5 gap-2" id="audio-tabs-list">
          <button onclick="selectAudio(1)" id="tab-audio-1" class="py-2.5 px-3 rounded-xl text-xs font-bold bg-[#101D35] text-white shadow-sm text-left transition-all">
            <div class="font-extrabold text-sm">Audio 1</div>
            <div class="text-[10px] text-[#93C5FD] truncate">/iː/ - /ɪ/ & /e/ - /æ/</div>
          </button>
          <button onclick="selectAudio(2)" id="tab-audio-2" class="py-2.5 px-3 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1] text-left transition-all">
            <div class="font-extrabold text-sm">Audio 2</div>
            <div class="text-[10px] text-[#667085] truncate">/ɑː/ - /ʌ/ & /ɒ/ - /ɔː/</div>
          </button>
          <button onclick="selectAudio(3)" id="tab-audio-3" class="py-2.5 px-3 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1] text-left transition-all">
            <div class="font-extrabold text-sm">Audio 3</div>
            <div class="text-[10px] text-[#667085] truncate">/uː/ - /ʊ/ & /ɜː/ - /ə/</div>
          </button>
          <button onclick="selectAudio(4)" id="tab-audio-4" class="py-2.5 px-3 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1] text-left transition-all">
            <div class="font-extrabold text-sm">Audio 4</div>
            <div class="text-[10px] text-[#667085] truncate">Nguyên âm đôi (Diphthongs)</div>
          </button>
          <button onclick="selectAudio(5)" id="tab-audio-5" class="py-2.5 px-3 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1] text-left transition-all">
            <div class="font-extrabold text-sm">Audio 5</div>
            <div class="text-[10px] text-[#667085] truncate">Phụ âm /s/ - /z/, /θ/ - /ð/</div>
          </button>
        </div>
      </div>

      <!-- Hàng 2: Chọn Chế Độ Đọc (Cả 2 vai hoặc từng Speaker) -->
      <div class="pt-4 border-t border-[#E5EAF1] flex flex-col md:flex-row md:items-center justify-between gap-4">
        
        <div class="flex items-center gap-3 flex-wrap">
          <label class="text-xs font-bold text-[#172033] uppercase tracking-wider shrink-0">
            2. Chế độ đọc:
          </label>
          <div class="flex items-center gap-2 flex-wrap">
            <button onclick="selectSpeaker('all')" id="tab-spk-all" class="px-4 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] text-white shadow-sm flex items-center gap-1.5 transition-all">
              <i data-lucide="users" class="w-3.5 h-3.5"></i>
              <span>Cả 2 vai (Toàn bài)</span>
            </button>
            <button onclick="selectSpeaker(1)" id="tab-spk-1" class="px-4 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] flex items-center gap-1.5 transition-all">
              <i data-lucide="user" class="w-3.5 h-3.5"></i>
              <span>Chỉ Speaker 1</span>
            </button>
            <button onclick="selectSpeaker(2)" id="tab-spk-2" class="px-4 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] flex items-center gap-1.5 transition-all">
              <i data-lucide="user" class="w-3.5 h-3.5"></i>
              <span>Chỉ Speaker 2</span>
            </button>
            <button onclick="toggleSplitMode()" id="btn-split-mode" class="px-3.5 py-2 rounded-xl text-xs font-bold bg-[#ECFDF3] text-[#15803D] border border-[#86EFAC] flex items-center gap-1.5 transition-all" title="Bật để chia nhỏ từng câu ngắn, dễ thu và ghép từng đoạn">
              <i data-lucide="scissors" class="w-3.5 h-3.5"></i>
              <span id="label-split-mode">Đang chia nhỏ từng câu</span>
            </button>
          </div>
        </div>

        <!-- Tiến độ thu âm của bài hiện tại -->
        <div class="flex items-center gap-3 bg-[#F8FAFC] border border-[#E5EAF1] px-3.5 py-2 rounded-xl">
          <div class="text-xs font-semibold text-[#667085]">Tiến độ thu:</div>
          <div class="w-32 bg-[#E2E8F0] h-2 rounded-full overflow-hidden">
            <div id="studio-progress-bar" class="bg-[#16A36A] h-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="studio-progress-text" class="text-xs font-bold font-mono text-[#172033]">0 / 6 câu</span>
        </div>

      </div>

      <!-- Hàng 3: BỘ ĐIỀU KHIỂN TỐC ĐỘ PHÁT MẪU BẢN XỨ (NHANH / VỪA / CHẬM) -->
      <div class="pt-4 border-t border-[#E5EAF1] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex items-center gap-2.5 flex-wrap">
          <label class="text-xs font-bold text-[#172033] uppercase tracking-wider flex items-center gap-1.5 shrink-0">
            <i data-lucide="gauge" class="w-3.5 h-3.5 text-[#1D4ED8]"></i> 3. Tốc độ đọc mẫu:
          </label>
          <div class="inline-flex rounded-xl border border-[#CBD5E1] bg-[#F1F5F9] p-1 gap-1">
            <button onclick="setGlobalSpeed(0.5)" id="btn-speed-0.5" class="px-3 py-1.5 rounded-lg text-xs font-bold text-[#475569] hover:text-[#101D35] hover:bg-white transition-all flex items-center gap-1.5">
              <span>🐌 0.5x</span> <span class="hidden sm:inline">(Rất chậm - Nghe rõ âm)</span>
            </button>
            <button onclick="setGlobalSpeed(0.75)" id="btn-speed-0.75" class="px-3 py-1.5 rounded-lg text-xs font-bold text-[#475569] hover:text-[#101D35] hover:bg-white transition-all flex items-center gap-1.5">
              <span>🐢 0.75x</span> <span class="hidden sm:inline">(Chậm - Dễ nhại)</span>
            </button>
            <button onclick="setGlobalSpeed(1.0)" id="btn-speed-1.0" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-[#1D4ED8] text-white shadow-xs transition-all flex items-center gap-1.5">
              <span>🎯 1.0x</span> <span class="hidden sm:inline">(Chuẩn đàm thoại)</span>
            </button>
          </div>
        </div>

        <div class="text-xs text-[#16A36A] font-semibold flex items-center gap-1.5 bg-[#ECFDF3] px-3 py-1.5 rounded-xl border border-[#A6F4C5]">
          <i data-lucide="check-check" class="w-4 h-4 text-[#16A36A]"></i>
          <span>50/50 câu mẫu bản xứ đã lưu sẵn • Bấm phát ngay lập tức</span>
        </div>
      </div>

      <!-- Hàng 4: Bộ Lọc AI Thông Minh (Smart Silence Trimming & Audio Denoiser) -->
      <div class="pt-4 border-t border-[#E5EAF1] bg-[#F8FAFC] -mx-5 -mb-5 sm:-mx-6 sm:-mb-6 p-4 sm:p-5 rounded-b-2xl space-y-3">
        <div class="flex items-center justify-between flex-wrap gap-2">
          <span class="text-xs font-bold text-[#172033] uppercase tracking-wider flex items-center gap-1.5">
            <i data-lucide="sparkles" class="w-3.5 h-3.5 text-[#1D4ED8]"></i> 4. Công Nghệ Xử Lý & Cắt Ghép Âm Thanh (Dual-Engine):
          </span>
          <span class="text-[11px] font-semibold text-[#16A36A] bg-[#ECFDF3] px-2 py-0.5 rounded border border-[#A6F4C5]">
            Hỗ trợ cả Web Audio Trực Tiếp & FFmpeg
          </span>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5 text-xs text-[#334155]">
          <label class="flex items-center gap-2 p-2.5 rounded-xl border border-[#E2E8F0] bg-white cursor-pointer hover:border-[#CBD5E1] transition-all">
            <input type="checkbox" id="chk-clean-noise" checked class="w-4 h-4 text-[#1D4ED8] rounded">
            <div>
              <div class="font-bold text-[#172033]">Khử ồn & làm trong giọng</div>
              <div class="text-[10px] text-[#64748B]">Lọc tạp âm và micro-fades chống nổ bụp</div>
            </div>
          </label>

          <label class="flex items-center gap-2 p-2.5 rounded-xl border border-[#E2E8F0] bg-white cursor-pointer hover:border-[#CBD5E1] transition-all">
            <input type="checkbox" id="chk-trim-silence" checked class="w-4 h-4 text-[#1D4ED8] rounded">
            <div>
              <div class="font-bold text-[#172033]">Cắt khoảng lặng thừa (VAD)</div>
              <div class="text-[10px] text-[#64748B]">Tự động xóa dead-air đầu/cuối mỗi câu</div>
            </div>
          </label>

          <label class="flex items-center gap-2 p-2.5 rounded-xl border border-[#E2E8F0] bg-white cursor-pointer hover:border-[#CBD5E1] transition-all">
            <input type="checkbox" id="chk-normalize" checked class="w-4 h-4 text-[#1D4ED8] rounded">
            <div>
              <div class="font-bold text-[#172033]">Chuẩn hóa âm lượng Peak/EBU</div>
              <div class="text-[10px] text-[#64748B]">Cân bằng âm giữa các câu đồng đều</div>
            </div>
          </label>
        </div>

        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-2">
          <div class="flex items-center gap-4 text-xs text-[#667085] flex-wrap">
            <label class="flex items-center gap-2 cursor-pointer">
              <input type="checkbox" id="chk-auto-fallback" class="w-4 h-4 text-[#1D4ED8] rounded">
              <span>Bù giọng mẫu cho câu chưa thu (chỉ bật nếu cần)</span>
            </label>
            <div class="flex items-center gap-1.5">
              <span>Khoảng nghỉ:</span>
              <select id="sel-silence-ms" class="text-xs bg-white border border-[#CBD5E1] rounded-lg px-2 py-1 font-semibold text-[#172033]">
                <option value="250">250ms (Nhanh)</option>
                <option value="350" selected>350ms (Tự nhiên)</option>
                <option value="500">500ms (Rõ ràng)</option>
              </select>
            </div>
          </div>

          <!-- Nút Ghép Âm Thanh Chính -->
          <button onclick="mergeRecordedSentences()" id="btn-merge-all" class="w-full sm:w-auto px-6 py-2.5 rounded-xl bg-gradient-to-r from-[#101D35] to-[#1D4ED8] hover:from-[#172B4D] hover:to-[#1E40AF] text-white text-xs font-bold shadow-md hover:shadow-lg flex items-center justify-center gap-2 transition-all">
            <i data-lucide="scissors" class="w-4 h-4 text-[#38BDF8]"></i>
            <span id="label-merge-btn">GHÉP THÀNH BÀI NỘP HOÀN CHỈNH (.MP3 / .WAV)</span>
          </button>
        </div>
      </div>

    </div>

    <!-- 2. KẾT QUẢ BÀI NỘP SAU KHI GHÉP (Ẩn mặc định, hiển thị khi ghép xong) -->
    <div id="merged-result-card" class="hidden bg-[#F0FDF4] border-2 border-[#16A36A] rounded-2xl p-5 sm:p-6 shadow-sm space-y-4">
      <div class="flex items-center justify-between flex-wrap gap-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-[#16A36A] text-white flex items-center justify-center font-bold">
            <i data-lucide="check" class="w-5 h-5"></i>
          </div>
          <div>
            <h3 class="font-bold text-sm text-[#172033]" id="merged-title-text">Bài Nộp Hoàn Chỉnh Đã Sẵn Sàng!</h3>
            <p class="text-xs text-[#16A36A] font-semibold mt-0.5" id="merged-status-details">
              Đã lọc sạch tạp âm, cắt khoảng lặng thừa và chuẩn hóa âm lượng theo chuẩn quốc tế.
            </p>
          </div>
        </div>
        <a id="merged-download-btn" href="#" download class="px-5 py-2.5 rounded-xl bg-[#16A36A] hover:bg-[#15803D] text-white text-xs font-bold flex items-center gap-2 shadow-sm transition-all">
          <i data-lucide="download" class="w-4 h-4"></i>
          <span>Tải File Nộp Bài</span>
        </a>
      </div>
      <audio id="merged-audio-player" controls class="w-full h-11 rounded-lg"></audio>
    </div>

    <!-- 3. DANH SÁCH CÁC CÂU CỦA BÀI (THU ÂM, NGHE MẪU ĐA TỐC ĐỘ, ĐÁNH GIÁ AI KHÔNG CẦN KEY) -->
    <div class="space-y-4" id="sentences-container">
      <!-- Sẽ được render tự động bằng Javascript -->
    </div>

    </section>
  </main>

  <!-- ============================================== -->
  <!-- FOOTER & AUTHOR INFO                           -->
  <!-- ============================================== -->
  <footer class="mt-auto border-t border-[#E5EAF1] bg-white py-6">
    <div class="max-w-6xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-[#667085]">
      
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-[#101D35] to-[#1D4ED8] text-white flex items-center justify-center font-bold text-xs shadow-sm">
          TĐT
        </div>
        <div>
          <div class="font-bold text-[#172033] text-sm flex items-center gap-2">
            <span>Trần Đức Tình</span>
            <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-[#EFF6FF] text-[#1D4ED8] border border-[#BFDBFE]">Tác Giả & Phát Triển</span>
          </div>
          <div class="text-[11px] text-[#667085] mt-0.5">Môn học: Luyện Âm Căn Bản (LACB) • VB2 Ngôn Ngữ Anh</div>
        </div>
      </div>

      <div class="flex items-center gap-2.5 flex-wrap">
        <a href="https://zalo.me/0352911750" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[#0068FF] hover:bg-[#0052CC] text-white font-bold text-xs shadow-xs transition-all">
          <span class="w-4 h-4 rounded-full bg-white text-[#0068FF] flex items-center justify-center text-[9px] font-black">Z</span>
          <span>Zalo: 0352911750</span>
        </a>
        <a href="tel:0352911750" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[#F1F5F9] hover:bg-[#E2E8F0] text-[#172033] font-semibold text-xs border border-[#CBD5E1] transition-all">
          <i data-lucide="phone" class="w-3.5 h-3.5 text-[#16A36A]"></i>
          <span>Gọi: 0352911750</span>
        </a>
      </div>

    </div>
  </footer>

  <!-- ============================================== -->
  <!-- TOAST NOTIFICATION CONTAINER                   -->
  <!-- ============================================== -->
  <div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2.5 pointer-events-none"></div>

  <!-- ============================================== -->
  <!-- SCRIPT LOGIC                                   -->
  <!-- ============================================== -->
  <script>
    // Embedded full 5-Audio database & 6-Set Final Exam database
    const EMBEDDED_SCRIPTS = __EMBEDDED_SCRIPTS_PLACEHOLDER__;
    const EMBEDDED_EXAM = __EMBEDDED_EXAM_PLACEHOLDER__;

    // State Variables
    let currentAppMode = 'exam'; // 'exam' | 'audio'
    let currentAudio = 1;
    let currentSpeaker = 'all';
    let splitSentencesMode = true;
    let currentPlaybackSpeed = 1.0; // 0.75, 1.0, 1.25
    let currentSampleAudio = null;
    let currentActiveSampleBtn = null;
    let scriptDatabase = EMBEDDED_SCRIPTS;
    let examDatabase = EMBEDDED_EXAM;
    let recordedChunksMap = {}; // key: `${audio}_${speaker}_${sentenceIdx}` -> { blob, base64, duration, spokenText, evalData }
    let examChunksMap = {};     // key: `${setId}_p${part}_${idx}` -> { blob, base64, blobUrl, duration, spokenText, evalData }
    let currentExamSet = 1;
    let currentExamPart = 1;    // 1: Minimal Pairs, 2: Vocabulary, 3: Dialogue

    let activeRecorder = null;
    let activeRecordingIndex = null;
    let recordingTimer = null;
    let recordingSeconds = 0;
    let activeSttRecognition = null;
    let currentTranscript = "";

    function safeCreateIcons() {
      if (window.lucide && typeof window.lucide.createIcons === 'function') {
        window.lucide.createIcons();
      }
    }

    // Focus pairs titles
    const FOCUS_PAIRS = {
      1: "peel /iː/ vs pill /ɪ/ • leave vs live • leak vs lick • pen vs pan • sheep vs ship",
      2: "park /ɑː/ vs truck /ʌ/ • barn vs hut • cod /ɒ/ vs cord /ɔː/ • cap vs cup",
      3: "pool /uː/ vs pull /ʊ/ • fool vs full • bird /ɜː/ vs bud /ə/ • worker vs walker",
      4: "pie /aɪ/ • pear /eə/ vs peer /ɪə/ • road /əʊ/ vs rode • fine vs phone",
      5: "sink /s/ vs zinc /z/ • bus vs buzz • think /θ/ vs this /ð/ • mouth vs breathe"
    };

    // Initialize App
    async function initApp() {
      safeCreateIcons();
      try {
        const [resS, resE] = await Promise.all([
          fetch('/api/scripts').catch(() => null),
          fetch('/api/exam-data').catch(() => null)
        ]);
        if (resS && resS.ok && (resS.headers.get('content-type') || '').includes('application/json')) {
          const remote = await resS.json();
          if (remote && Object.keys(remote).length > 0) scriptDatabase = remote;
        }
        if (resE && resE.ok && (resE.headers.get('content-type') || '').includes('application/json')) {
          const remoteE = await resE.json();
          if (remoteE && Object.keys(remoteE).length > 0) examDatabase = remoteE;
        }
      } catch (e) {}
      renderExamSets();
      renderExamItems();
      renderSentences();
    }

    // Select Audio 1..5
    function selectAudio(num) {
      currentAudio = num;
      for (let i = 1; i <= 5; i++) {
        const tab = document.getElementById(`tab-audio-${i}`);
        if (tab) {
          if (i === num) {
            tab.className = "py-2.5 px-3 rounded-xl text-xs font-bold bg-[#101D35] text-white shadow-sm text-left transition-all";
          } else {
            tab.className = "py-2.5 px-3 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1] text-left transition-all";
          }
        }
      }
      const focusLabel = document.getElementById('current-focus-pairs-label');
      if (focusLabel) {
        focusLabel.innerText = "Cặp âm: " + (FOCUS_PAIRS[num] || "");
      }
      stopSampleAudio();
      renderSentences();
    }

    // Select Speaker ('all', 1, or 2)
    function selectSpeaker(spk) {
      currentSpeaker = spk;
      ['all', 1, 2].forEach(id => {
        const btn = document.getElementById(`tab-spk-${id}`);
        if (!btn) return;
        if (id === spk) {
          btn.className = "px-4 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] text-white shadow-sm flex items-center gap-1.5 transition-all";
        } else {
          btn.className = "px-4 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] flex items-center gap-1.5 transition-all";
        }
      });
      stopSampleAudio();
      renderSentences();
    }

    // Set Global Speed (0.5, 0.75, 1.0)
    function setGlobalSpeed(speed) {
      currentPlaybackSpeed = speed;
      [0.5, 0.75, 1.0].forEach(s => {
        ['btn-speed-', 'exam-btn-speed-'].forEach(prefix => {
          const btn = document.getElementById(`${prefix}${s}`);
          if (btn) {
            if (s === speed) {
              btn.className = "px-3 py-1.5 rounded-lg text-xs font-bold bg-[#1D4ED8] text-white shadow-xs transition-all flex items-center gap-1.5";
            } else {
              btn.className = "px-3 py-1.5 rounded-lg text-xs font-bold text-[#475569] hover:text-[#101D35] hover:bg-white transition-all flex items-center gap-1.5";
            }
          }
        });
      });

      // Update speed tags on all cards
      document.querySelectorAll('[id^="speed-tag-"], [id^="exam-speed-tag-"]').forEach(tag => {
        tag.innerText = `${speed}x`;
      });

      // If audio is currently playing, adjust its playbackRate in real-time
      if (currentSampleAudio && !currentSampleAudio.paused) {
        currentSampleAudio.playbackRate = speed;
      }
      showToast('info', 'Đã đổi tốc độ', `Tốc độ đọc mẫu hiện tại: ${speed}x`);
    }

    function toggleSplitMode() {
      splitSentencesMode = !splitSentencesMode;
      const btn = document.getElementById('btn-split-mode');
      const lbl = document.getElementById('label-split-mode');
      if (btn && lbl) {
        if (splitSentencesMode) {
          btn.className = "px-3.5 py-2 rounded-xl text-xs font-bold bg-[#ECFDF3] text-[#15803D] border border-[#86EFAC] flex items-center gap-1.5 transition-all";
          lbl.innerText = "Đang chia nhỏ từng câu";
        } else {
          btn.className = "px-3.5 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] flex items-center gap-1.5 transition-all";
          lbl.innerText = "Gộp theo lượt thoại";
        }
      }
      stopSampleAudio();
      renderSentences();
    }

    function getSentenceKeyFor(audioNum, s) {
      const spk = s && s.speaker ? s.speaker : currentSpeaker;
      const idx = s && typeof s.spkIdx === 'number' ? s.spkIdx : 0;
      const sub = s && s.isSubSplit ? `_sub_${s.subIdx}` : '';
      return `${audioNum}_${spk}_${idx}${sub}`;
    }

    function splitIntoSentences(text) {
      if (!text) return [];
      return text.trim().split(/(?<=[.!?])\s+/).map(p => p.trim()).filter(Boolean);
    }

    function splitGuideSentences(guideText, expectedCount) {
      if (!guideText) return [];
      const strictParts = guideText.trim().split(/(?<=[.!?]\s[↗↘])\s*\|\s*/).map(p => p.trim()).filter(Boolean);
      if (strictParts.length === expectedCount) return strictParts;
      const allParts = guideText.trim().split(/\s*\|\s*/).map(p => p.trim()).filter(Boolean);
      if (allParts.length === expectedCount) return allParts;
      return [guideText];
    }

    function getCurrentSentenceList() {
      const data = scriptDatabase[currentAudio] || scriptDatabase[String(currentAudio)];
      if (!data) return [];
      const spk1 = (data.speaker_1 || []).map((s, i) => ({ ...s, speaker: 1, spkIdx: i }));
      const spk2 = (data.speaker_2 || []).map((s, i) => ({ ...s, speaker: 2, spkIdx: i }));
      let baseList = [];
      if (currentSpeaker === 1) baseList = spk1;
      else if (currentSpeaker === 2) baseList = spk2;
      else {
        const maxLen = Math.max(spk1.length, spk2.length);
        for (let i = 0; i < maxLen; i++) {
          if (i < spk1.length) baseList.push(spk1[i]);
          if (i < spk2.length) baseList.push(spk2[i]);
        }
      }

      if (!splitSentencesMode) return baseList;

      const splitList = [];
      baseList.forEach(s => {
        const textParts = splitIntoSentences(s.text);
        if (textParts.length <= 1) {
          splitList.push({ ...s, subIdx: 0, isSubSplit: false });
          return;
        }
        const rawIpa = (s.ipa || '').replace(/^\/|\/$/g, '');
        const ipaParts = splitIntoSentences(rawIpa);
        const viParts = splitIntoSentences(s.vi || '');
        const guideParts = splitGuideSentences(s.vi_guide || '', textParts.length);

        textParts.forEach((tp, j) => {
          splitList.push({
            ...s,
            text: tp,
            ipa: ipaParts.length === textParts.length ? `/${ipaParts[j]}/` : (j === 0 ? s.ipa : ''),
            vi: viParts.length === textParts.length ? viParts[j] : (j === 0 ? s.vi : ''),
            vi_guide: guideParts.length === textParts.length ? guideParts[j] : (j === 0 ? s.vi_guide : ''),
            subIdx: j,
            isSubSplit: true
          });
        });
      });
      return splitList;
    }

    // Stop currently playing sample audio
    function stopSampleAudio() {
      if (currentSampleAudio) {
        try {
          currentSampleAudio.pause();
          currentSampleAudio.currentTime = 0;
        } catch (e) {}
        currentSampleAudio = null;
      }
      if (window.speechSynthesis) {
        try { window.speechSynthesis.cancel(); } catch (e) {}
      }
      if (currentActiveSampleBtn) {
        currentActiveSampleBtn.classList.remove('playing-pulse', 'ring-2', 'ring-[#1D4ED8]');
        currentActiveSampleBtn = null;
      }
    }

    // Instant Native Sample Playback with Speed Control
    function playNativeSample(idx, speed, btnElement) {
      const sentences = getCurrentSentenceList();
      const s = sentences[idx];
      if (!s) return;

      const chosenSpeed = (typeof speed === 'number' && speed > 0) ? speed : currentPlaybackSpeed;
      stopSampleAudio();

      if (s.isSubSplit) {
        speakWebSpeech(s.text, chosenSpeed, btnElement);
        return;
      }

      const samplePath = `sample_audio/audio_${currentAudio}_spk_${s.speaker}_sent_${s.spkIdx}.mp3`;
      const audio = new Audio(samplePath);
      audio.playbackRate = chosenSpeed;
      currentSampleAudio = audio;

      if (btnElement) {
        currentActiveSampleBtn = btnElement;
        btnElement.classList.add('playing-pulse', 'ring-2', 'ring-[#1D4ED8]');
      }

      audio.onended = () => {
        stopSampleAudio();
      };

      audio.onerror = () => {
        // Fallback to Web Speech API (Offline, Instant, Zero Key)
        speakWebSpeech(s.text, chosenSpeed, btnElement);
      };

      audio.play().catch(err => {
        // Fallback on browser autoplay block
        speakWebSpeech(s.text, chosenSpeed, btnElement);
      });
    }

    function speakWebSpeech(text, speed, btnElement) {
      if (!('speechSynthesis' in window)) return;
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = 'en-US';
      u.rate = speed || 1.0;
      const voices = window.speechSynthesis.getVoices();
      const enVoice = voices.find(v => v.lang.startsWith('en') && (v.name.includes('Natural') || v.name.includes('Google') || v.name.includes('US')));
      if (enVoice) u.voice = enVoice;

      u.onend = () => {
        if (btnElement) btnElement.classList.remove('playing-pulse', 'ring-2', 'ring-[#1D4ED8]');
      };
      u.onerror = () => {
        if (btnElement) btnElement.classList.remove('playing-pulse', 'ring-2', 'ring-[#1D4ED8]');
      };
      window.speechSynthesis.speak(u);
    }

    // Render sentences list
    function renderSentences() {
      const container = document.getElementById('sentences-container');
      if (!container) return;

      const sentences = getCurrentSentenceList();
      if (!sentences || sentences.length === 0) {
        container.innerHTML = `
          <div class="bg-white border border-[#E5EAF1] rounded-2xl p-8 text-center text-[#667085]">
            <i data-lucide="info" class="w-8 h-8 text-[#94A3B8] mx-auto mb-2"></i>
            Chưa có kịch bản cho Audio ${currentAudio} - Speaker ${currentSpeaker}
          </div>
        `;
        safeCreateIcons();
        return;
      }

      let html = '';
      let recordedCount = 0;

      sentences.forEach((s, idx) => {
        const itemKey = getSentenceKeyFor(currentAudio, s);
        const rec = recordedChunksMap[itemKey];
        const hasRec = Boolean(rec);
        if (hasRec) recordedCount++;
        const spkBadge = s.speaker === 1
          ? `<span class="px-2 py-0.5 rounded-md text-[11px] font-bold bg-[#EFF6FF] text-[#1D4ED8] border border-[#BFDBFE]">Speaker 1</span>`
          : `<span class="px-2 py-0.5 rounded-md text-[11px] font-bold bg-[#F5F3FF] text-[#6D28D9] border border-[#DDD6FE]">Speaker 2</span>`;

        html += `
          <div id="sentence-card-${idx}" class="bg-white border ${hasRec ? 'border-[#A6F4C5] bg-[#F0FDF4]/30' : 'border-[#E5EAF1]'} rounded-2xl p-5 sm:p-6 shadow-sm transition-all space-y-3.5">
            
            <!-- Header Câu & Nghe Mẫu Tùy Chỉnh Tốc Độ -->
            <div class="flex items-center justify-between flex-wrap gap-2.5">
              <div class="flex items-center gap-2 flex-wrap">
                <span class="px-2.5 py-1 rounded-lg text-xs font-bold ${hasRec ? 'bg-[#ECFDF3] text-[#16A36A] border border-[#A6F4C5]' : 'bg-[#F5F7FA] text-[#667085] border border-[#E5EAF1]'} font-mono">
                  Câu ${idx + 1} / ${sentences.length}
                </span>
                ${spkBadge}
                <span id="badge-status-${idx}" class="text-xs font-semibold ${hasRec ? 'text-[#16A36A]' : 'text-[#667085]'} flex items-center gap-1">
                  ${hasRec ? `<i data-lucide="check-circle-2" class="w-3.5 h-3.5 text-[#16A36A]"></i> Đã thu (${rec.duration || 0}s)` : `<i data-lucide="circle-dashed" class="w-3.5 h-3.5 text-[#94A3B8]"></i> Chưa thu`}
                </span>
              </div>

              <!-- Cụm nút Nghe Mẫu Đa Tốc Độ -->
              <div class="flex items-center gap-1.5 flex-wrap">
                <button onclick="playNativeSample(${idx}, currentPlaybackSpeed, this)" id="btn-sample-${idx}" class="text-xs font-bold bg-[#EFF6FF] hover:bg-[#DBEAFE] text-[#1D4ED8] border border-[#BFDBFE] px-3 py-1.5 rounded-xl transition-all flex items-center gap-1.5 shadow-xs">
                  <i data-lucide="volume-2" class="w-3.5 h-3.5 text-[#1D4ED8]"></i>
                  <span>Nghe Mẫu (<span id="speed-tag-${idx}">${currentPlaybackSpeed}x</span>)</span>
                </button>
                <div class="inline-flex rounded-lg border border-[#CBD5E1] bg-[#F8FAFC] p-0.5 text-[11px] font-bold">
                  <button onclick="playNativeSample(${idx}, 0.5, this)" title="Nghe câu này ở tốc độ rất chậm 0.5x" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white transition-all">0.5x</button>
                  <button onclick="playNativeSample(${idx}, 0.75, this)" title="Nghe câu này ở tốc độ chậm 0.75x" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white transition-all">0.75x</button>
                  <button onclick="playNativeSample(${idx}, 1.0, this)" title="Nghe câu này ở tốc độ chuẩn 1.0x" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white transition-all">1.0x</button>
                </div>
              </div>
            </div>

            <!-- Nội Dung Lời Thoại, Phiên Âm IPA & Ngữ Điệu Tiếng Việt -->
            <div class="space-y-1.5">
              <div class="text-base sm:text-lg font-bold text-[#172033] tracking-tight leading-relaxed">
                ${escapeHtml(s.text)}
              </div>
              ${s.ipa ? `<div class="text-xs sm:text-sm text-[#1D4ED8] font-mono tracking-wider font-semibold">${escapeHtml(s.ipa)}</div>` : ''}
              ${s.vi_guide ? `
                <div class="px-3 py-2 rounded-xl bg-[#FFFBEB] border border-[#FDE68A] text-xs sm:text-sm text-[#92400E] font-semibold leading-relaxed">
                  <span class="font-bold text-[#B45309]">🗣️ Đọc theo ngữ điệu:</span> ${escapeHtml(s.vi_guide)}
                </div>
              ` : ''}
              ${s.vi ? `<div class="text-xs text-[#667085] italic">${escapeHtml(s.vi)}</div>` : ''}
            </div>

            <!-- Thanh Hành Động: Thu âm / Dừng / Chấm điểm AI / Nghe lại -->
            <div class="pt-3 border-t border-[#E5EAF1] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div class="flex items-center gap-2 flex-wrap">
                
                <!-- Nút Thu Âm -->
                <button onclick="toggleRecord(${idx})" id="btn-rec-${idx}" class="px-4 py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 ${hasRec ? 'bg-white text-[#172033] border border-[#E5EAF1] hover:bg-[#F5F7FA]' : 'bg-[#DC4545] hover:bg-[#B91C1C] text-white shadow-sm'}">
                  <i data-lucide="mic" class="w-3.5 h-3.5"></i>
                  <span id="label-rec-${idx}">${hasRec ? 'Thu lại câu này' : 'Bắt đầu thu âm'}</span>
                </button>
                <span id="timer-rec-${idx}" class="text-xs font-mono font-bold text-[#DC4545] hidden">00:00</span>

                <!-- Nút Chấm Điểm Phát Âm AI Tức Thì (Không cần key) -->
                <button onclick="evaluateSentence(${idx})" id="btn-eval-${idx}" class="${hasRec ? 'inline-flex' : 'hidden'} px-3.5 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] hover:bg-[#1E40AF] text-white items-center gap-1.5 shadow-sm transition-all">
                  <i data-lucide="target" class="w-3.5 h-3.5"></i>
                  <span>Chấm Điểm Phát Âm AI</span>
                </button>

              </div>

              <!-- Player nghe lại giọng người dùng đã thu -->
              <div id="player-container-${idx}" class="${hasRec ? 'flex' : 'hidden'} items-center gap-2">
                <span class="text-xs text-[#667085] font-semibold">Giọng của bạn:</span>
                <audio id="audio-preview-${idx}" controls src="${hasRec ? rec.blobUrl : ''}" class="h-8 max-w-[220px] rounded-lg"></audio>
              </div>
            </div>

            <!-- Khung Kết Quả Đánh Giá Phát Âm AI (Nếu đã chấm điểm) -->
            <div id="eval-result-box-${idx}" class="${hasRec && rec.evalData ? '' : 'hidden'} p-4 rounded-xl border border-[#E5EAF1] bg-[#F8FAFC] space-y-3">
              ${hasRec && rec.evalData ? renderEvaluationHtml(rec.evalData) : ''}
            </div>

          </div>
        `;
      });

      container.innerHTML = html;
      safeCreateIcons();
      updateProgress();
    }

    function escapeHtml(text) {
      if (!text) return '';
      return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    // Toggle recording
    async function toggleRecord(idx) {
      if (activeRecordingIndex !== null && activeRecordingIndex === idx) {
        stopRecording();
        return;
      }
      if (activeRecordingIndex !== null && activeRecordingIndex !== idx) {
        stopRecording();
      }
      startRecording(idx);
    }

    async function startRecording(idx) {
      try {
        currentTranscript = "";
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        let options = { mimeType: 'audio/webm' };
        if (!MediaRecorder.isTypeSupported('audio/webm')) {
          options = { mimeType: 'audio/mp4' };
        }

        activeRecorder = new MediaRecorder(stream, options);
        let audioChunks = [];

        // Speech recognition for instant transcript
        let altTranscript = "";
        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRec) {
          try {
            activeSttRecognition = new SpeechRec();
            activeSttRecognition.lang = 'en-US';
            activeSttRecognition.continuous = true;
            activeSttRecognition.interimResults = true;
            activeSttRecognition.maxAlternatives = 3;
            activeSttRecognition.onresult = (e) => {
              let t = '';
              let alts = '';
              for (let i = 0; i < e.results.length; i++) {
                t += e.results[i][0].transcript + ' ';
                for (let k = 0; k < e.results[i].length; k++) {
                  alts += e.results[i][k].transcript + ' ';
                }
              }
              currentTranscript = t.trim();
              altTranscript = alts.trim();
              const badgeEl = document.getElementById(`badge-status-${idx}`);
              if (badgeEl && currentTranscript) {
                badgeEl.innerHTML = `<span class="text-[#1D4ED8] font-bold">🎙️ "${escapeHtml(currentTranscript)}"</span>`;
              }
            };
            activeSttRecognition.start();
          } catch (e) {
            console.warn('STT start error:', e);
          }
        }

        activeRecorder.ondataavailable = (e) => {
          if (e.data.size > 0) audioChunks.push(e.data);
        };

        activeRecorder.onstop = async () => {
          clearInterval(recordingTimer);
          await stopSttAndFlush(activeSttRecognition);
          activeSttRecognition = null;
          stream.getTracks().forEach(t => t.stop());

          const mime = activeRecorder.mimeType || 'audio/webm';
          const blob = new Blob(audioChunks, { type: mime });
          const blobUrl = URL.createObjectURL(blob);
          const base64 = await blobToBase64(blob);

          const sentences = getCurrentSentenceList();
          const itemKey = getSentenceKeyFor(currentAudio, sentences[idx]);
          recordedChunksMap[itemKey] = {
            blob: blob,
            base64: base64,
            blobUrl: blobUrl,
            duration: recordingSeconds,
            spokenText: currentTranscript,
            altText: altTranscript
          };

          // Update UI
          const card = document.getElementById(`sentence-card-${idx}`);
          const btnRec = document.getElementById(`btn-rec-${idx}`);
          const labelRec = document.getElementById(`label-rec-${idx}`);
          const timerRec = document.getElementById(`timer-rec-${idx}`);
          const btnEval = document.getElementById(`btn-eval-${idx}`);
          const badgeStatus = document.getElementById(`badge-status-${idx}`);
          const playerCont = document.getElementById(`player-container-${idx}`);
          const audioPreview = document.getElementById(`audio-preview-${idx}`);

          if (card) card.className = "bg-white border border-[#A6F4C5] bg-[#F0FDF4]/30 rounded-2xl p-5 sm:p-6 shadow-sm transition-all space-y-3.5";
          if (btnRec) btnRec.className = "px-4 py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 bg-white text-[#172033] border border-[#E5EAF1] hover:bg-[#F5F7FA]";
          if (labelRec) labelRec.innerText = "Thu lại câu này";
          if (timerRec) timerRec.classList.add('hidden');
          if (btnEval) btnEval.classList.remove('hidden');
          if (badgeStatus) {
            badgeStatus.className = "text-xs font-semibold text-[#16A36A] flex items-center gap-1";
            badgeStatus.innerHTML = `<i data-lucide="check-circle-2" class="w-3.5 h-3.5 text-[#16A36A]"></i> Đã thu (${recordingSeconds}s)`;
          }
          if (playerCont) playerCont.classList.remove('hidden');
          if (audioPreview) audioPreview.src = blobUrl;

          updateProgress();
          showToast('success', 'Thu âm hoàn tất', `Câu ${idx + 1} (${recordingSeconds}s) đã được ghi lại thành công.`);
          safeCreateIcons();

          activeRecordingIndex = null;
          activeRecorder = null;
        };

        activeRecorder.start();
        activeRecordingIndex = idx;
        recordingSeconds = 0;

        const btnRec = document.getElementById(`btn-rec-${idx}`);
        const labelRec = document.getElementById(`label-rec-${idx}`);
        const timerRec = document.getElementById(`timer-rec-${idx}`);

        if (btnRec) btnRec.className = "px-4 py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 bg-[#DC4545] text-white recording-pulse shadow-sm";
        if (labelRec) labelRec.innerText = "Dừng thu âm";
        if (timerRec) {
          timerRec.classList.remove('hidden');
          timerRec.innerText = "00:00";
        }

        recordingTimer = setInterval(() => {
          recordingSeconds++;
          const mins = String(Math.floor(recordingSeconds / 60)).padStart(2, '0');
          const secs = String(recordingSeconds % 60).padStart(2, '0');
          if (timerRec) timerRec.innerText = `${mins}:${secs}`;
        }, 1000);

      } catch (err) {
        showToast('error', 'Lỗi Micro', 'Không thể truy cập microphone: ' + err.message);
        activeRecordingIndex = null;
      }
    }

    function stopRecording() {
      if (activeRecorder && activeRecorder.state === 'recording') {
        activeRecorder.stop();
      }
    }

    function blobToBase64(blob) {
      return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onloadend = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(blob);
      });
    }

    // Evaluate sentence - 100% Keyless AI with Safe Fallback
    async function evaluateSentence(idx) {
      const sentences = getCurrentSentenceList();
      const sentenceObj = sentences[idx];
      const itemKey = getSentenceKeyFor(currentAudio, sentenceObj);
      const rec = recordedChunksMap[itemKey];
      if (!rec || !rec.base64) {
        showToast('warning', 'Chưa thu âm', 'Vui lòng thu âm câu này trước khi chấm điểm.');
        return;
      }

      const targetText = sentenceObj.text;
      const targetIpa = sentenceObj.ipa || "";

      const btnEval = document.getElementById(`btn-eval-${idx}`);
      const evalBox = document.getElementById(`eval-result-box-${idx}`);

      if (btnEval) {
        btnEval.disabled = true;
        btnEval.innerHTML = `<i data-lucide="loader" class="w-3.5 h-3.5 animate-spin"></i> Đang chấm điểm...`;
        safeCreateIcons();
      }

      try {
        const res = await fetch('/api/voice/evaluate', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            audioBase64: rec.base64,
            targetText: targetText,
            targetIpa: targetIpa,
            spokenText: rec.spokenText || "",
            audioNum: currentAudio
          })
        });

        const cType = res.headers.get('content-type') || '';
        if (res.ok && cType.includes('application/json')) {
          const data = await res.json();
          rec.evalData = data;
          if (evalBox) {
            evalBox.innerHTML = renderEvaluationHtml(data);
            evalBox.classList.remove('hidden');
          }
          safeCreateIcons();
          showToast('success', 'Chấm điểm thành công', `Điểm phát âm: ${data.score || 0}/100.`);
          return;
        }
        throw new Error("Local fallback");

      } catch (err) {
        // Fallback local evaluation (works completely offline, zero key)
        const samplePath = sentenceObj.isSubSplit ? null : `sample_audio/audio_${currentAudio}_spk_${sentenceObj.speaker}_sent_${sentenceObj.spkIdx}.mp3`;
        const fallbackData = await evaluateWithClientHybrid(targetText, rec.spokenText || "", rec.altText || "", rec.blob, samplePath);
        rec.evalData = fallbackData;
        if (evalBox) {
          evalBox.innerHTML = renderEvaluationHtml(fallbackData);
          evalBox.classList.remove('hidden');
        }
        safeCreateIcons();
        showToast('success', 'Chấm điểm thành công', `Điểm phát âm: ${fallbackData.score || 0}/100.`);
      } finally {
        if (btnEval) {
          btnEval.disabled = false;
          btnEval.innerHTML = `<i data-lucide="target" class="w-3.5 h-3.5"></i> Chấm Điểm Lại`;
          safeCreateIcons();
        }
      }
    }

    function renderEvaluationHtml(data) {
      const score = data.score || 0;
      let scoreColor = 'text-[#16A36A] border-[#A6F4C5] bg-[#ECFDF3]';
      if (score < 75) scoreColor = 'text-[#E9A23B] border-[#FEDF89] bg-[#FFFAEB]';
      if (score < 55) scoreColor = 'text-[#DC4545] border-[#FECDCA] bg-[#FEF3F2]';

      let wordsHtml = '';
      (data.wordsAnalysis || []).forEach(w => {
        let pillClass = 'bg-[#ECFDF3] text-[#16A36A] border-[#A6F4C5]';
        let icon = '<i data-lucide="check" class="w-3 h-3"></i>';
        if (w.status === 'warning') {
          pillClass = 'bg-[#FFFAEB] text-[#E9A23B] border-[#FEDF89]';
          icon = '<i data-lucide="alert-triangle" class="w-3 h-3"></i>';
        } else if (w.status === 'error') {
          pillClass = 'bg-[#FEF3F2] text-[#DC4545] border-[#FECDCA]';
          icon = '<i data-lucide="x" class="w-3 h-3"></i>';
        }
        wordsHtml += `
          <span class="word-chip ${pillClass}" title="${escapeHtml(w.feedback || '')}">
            ${icon}
            <span>${escapeHtml(w.word)}</span>
          </span>
        `;
      });

      const metrics = data.metrics || null;
      const metricsHtml = metrics ? `
        <div class="grid grid-cols-3 gap-2 py-2">
          <div class="p-2 rounded-lg bg-white border border-[#E5EAF1]">
            <div class="text-[10px] font-bold text-[#647085] uppercase">Chính xác từ</div>
            <div class="text-sm font-extrabold text-[#1D4ED8]">${metrics.accuracy}/100</div>
          </div>
          <div class="p-2 rounded-lg bg-white border border-[#E5EAF1]">
            <div class="text-[10px] font-bold text-[#647085] uppercase">Độ rõ âm (Mic)</div>
            <div class="text-sm font-extrabold text-[#16A36A]">${metrics.clarity}/100</div>
          </div>
          <div class="p-2 rounded-lg bg-white border border-[#E5EAF1]">
            <div class="text-[10px] font-bold text-[#647085] uppercase">Nhịp độ hơi</div>
            <div class="text-sm font-extrabold text-[#7C3AED]">${metrics.fluency}/100</div>
          </div>
        </div>
      ` : '';

      return `
        <div class="flex items-center justify-between flex-wrap gap-2 border-b border-[#E5EAF1] pb-2.5">
          <div class="flex items-center gap-2.5">
            <div class="px-3 py-1 rounded-lg font-bold text-xs border ${scoreColor} flex items-center gap-1.5">
              <i data-lucide="award" class="w-3.5 h-3.5"></i> ${score} / 100 điểm
            </div>
            <div class="text-xs font-bold text-[#172033]">${escapeHtml(data.grade || '')}</div>
          </div>
          <div class="text-[10px] text-[#667085] bg-white border border-[#E5EAF1] px-2 py-0.5 rounded flex items-center gap-1">
            <i data-lucide="cpu" class="w-3 h-3 text-[#1D4ED8]"></i> Engine: <strong class="text-[#172033]">${escapeHtml(data.engine || 'Hybrid Phonetic + WebAudio')}</strong>
          </div>
        </div>

        ${metricsHtml}

        <div>
          <div class="text-[11px] font-semibold text-[#475569] mb-2 px-2.5 py-1.5 rounded-lg bg-white border border-[#E2E8F0]">
            🗣️ Hệ thống nghe bạn đọc: <span class="font-bold text-[#101D35]">${data.spokenTranscript ? `"${escapeHtml(data.spokenTranscript)}"` : '(Chưa bắt được chữ — nói to, rõ 1–2s bằng Chrome/Edge)'}</span>
          </div>
          <div class="text-[10px] uppercase font-bold text-[#667085] mb-1">Chi tiết từng từ đã phát âm:</div>
          <div class="flex flex-wrap gap-1 leading-relaxed">
            ${wordsHtml}
          </div>
        </div>

        <div class="p-3 rounded-lg bg-white border border-[#E5EAF1] text-xs space-y-1">
          <div class="text-[11px] font-bold text-[#1D4ED8] flex items-center gap-1">
            <i data-lucide="lightbulb" class="w-3.5 h-3.5"></i> Nhận xét &amp; Khẩu hình:
          </div>
          <p class="text-[#667085] leading-relaxed text-[11px]">
            ${escapeHtml(data.generalAdvice || '')}
          </p>
        </div>
      `;
    }

    function buildExamPairsMap() {
      const map = {};
      Object.values(examDatabase || {}).forEach(s => {
        (s.part_1 || []).forEach(p => {
          const w1 = (p.w1 || '').toLowerCase();
          const w2 = (p.w2 || '').toLowerCase();
          if (w1 && w2) {
            map[w1] = { counter: w2, ipa: p.ipa1 || '' };
            map[w2] = { counter: w1, ipa: p.ipa2 || '' };
          }
        });
      });
      return map;
    }

    function strSimilarity(a, b) {
      if (a === b) return 1;
      const m = a.length, n = b.length;
      if (!m || !n) return 0;
      const dp = Array.from({ length: m + 1 }, () => Array(n + 1).fill(0));
      for (let i = 0; i <= m; i++) dp[i][0] = i;
      for (let j = 0; j <= n; j++) dp[0][j] = j;
      for (let i = 1; i <= m; i++) {
        for (let j = 1; j <= n; j++) {
          dp[i][j] = a[i - 1] === b[j - 1]
            ? dp[i - 1][j - 1]
            : 1 + Math.min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]);
        }
      }
      return 1 - dp[m][n] / Math.max(m, n);
    }

    const CLIENT_HOMOPHONE_GROUPS = [
      ["wait", "weight"], ["sale", "sail"], ["made", "maid"], ["here", "hear"],
      ["our", "hour"], ["by", "buy", "bye"], ["two", "too", "to"], ["for", "four"],
      ["see", "sea", "c"], ["right", "write"], ["no", "know"], ["pear", "pair"],
      ["bear", "bare"], ["wear", "where"], ["sun", "son"], ["one", "won"],
      ["red", "read"], ["led", "lead"], ["rode", "road"], ["meet", "meat"],
      ["week", "weak"], ["peace", "piece"], ["steal", "steel"], ["heal", "heel"],
      ["be", "bee"], ["in", "inn"], ["oh", "owe"], ["so", "sew", "sow"],
      ["new", "knew"], ["blew", "blue"], ["threw", "through"], ["wood", "would"],
      ["flour", "flower"], ["brake", "break"], ["tail", "tale"], ["male", "mail"],
      ["pale", "pail"], ["way", "weigh"], ["hey", "hay"], ["hi", "high"],
      ["eye", "i"], ["you", "u"], ["are", "r"], ["why", "y"],
      ["bean", "been"], ["cheque", "check"], ["wok", "walk"]
    ];
    const CLIENT_HOMOPHONE_MAP = {};
    CLIENT_HOMOPHONE_GROUPS.forEach(grp => grp.forEach(w => { CLIENT_HOMOPHONE_MAP[w] = grp; }));

    function isClientHomophone(w1, w2) {
      return Boolean(CLIENT_HOMOPHONE_MAP[w1] && CLIENT_HOMOPHONE_MAP[w1].includes(w2));
    }

    function phoneticKeyClient(w) {
      w = (w || '').toLowerCase().replace(/[^a-z]/g, '');
      if (!w) return '';
      w = w.replace(/^kn/, 'n').replace(/^wr/, 'r').replace(/^wh/, 'w');
      w = w.replace(/ph/g, 'f').replace(/ck/g, 'k').replace(/qu/g, 'kw');
      w = w.replace(/ee|ea/g, 'i').replace(/oo/g, 'u');
      w = w.replace(/sh/g, 'S').replace(/ch/g, 'C').replace(/th/g, 'T');
      return w.replace(/([a-z])\1+/g, '$1');
    }

    function stopSttAndFlush(sttInstance) {
      return new Promise((resolve) => {
        if (!sttInstance) { resolve(); return; }
        let finished = false;
        const done = () => {
          if (!finished) { finished = true; resolve(); }
        };
        const timer = setTimeout(done, 900);
        sttInstance.onend = () => { clearTimeout(timer); done(); };
        sttInstance.onerror = () => { clearTimeout(timer); done(); };
        try { sttInstance.stop(); } catch (e) { clearTimeout(timer); done(); }
      });
    }

    async function analyzeRecordedAudio(blob, sampleUrl) {
      const result = { clarity: 78, fluency: 80, activeSec: 0, rms: 0 };
      if (!blob) return result;
      try {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return result;
        const ctx = new AudioCtx();
        const arr = await blob.arrayBuffer();
        const buf = await ctx.decodeAudioData(arr.slice(0));
        const data = buf.getChannelData(0);
        const sr = buf.sampleRate;

        let sumSq = 0;
        let activeSamples = 0;
        let startIdx = data.length, endIdx = 0;
        for (let i = 0; i < data.length; i++) {
          const v = Math.abs(data[i]);
          sumSq += v * v;
          if (v > 0.012) {
            activeSamples++;
            if (i < startIdx) startIdx = i;
            if (i > endIdx) endIdx = i;
          }
        }
        const rms = Math.sqrt(sumSq / Math.max(1, data.length));
        const activeSec = endIdx > startIdx ? (endIdx - startIdx) / sr : buf.duration;
        result.rms = rms;
        result.activeSec = activeSec;

        // Clarity score from real mic RMS (0.01 = very quiet, 0.04+ = clear voice)
        if (rms < 0.004) result.clarity = 35;
        else if (rms < 0.012) result.clarity = 62;
        else if (rms < 0.025) result.clarity = 80;
        else result.clarity = Math.min(98, Math.round(85 + Math.min(13, (rms - 0.025) * 260)));

        // Fluency/Pacing score compared to native sample duration if available
        if (sampleUrl) {
          try {
            const resp = await fetch(sampleUrl);
            if (resp.ok) {
              const sArr = await resp.arrayBuffer();
              const sBuf = await ctx.decodeAudioData(sArr);
              const refSec = Math.max(0.4, sBuf.duration);
              const ratio = activeSec / refSec;
              // Ideal pacing ratio: 0.75x - 1.35x of native sample
              const diff = Math.abs(1 - ratio);
              result.fluency = Math.max(50, Math.min(98, Math.round(98 - diff * 55)));
            }
          } catch (e) {}
        }
        try { await ctx.close(); } catch (e) {}
      } catch (e) {}
      return result;
    }

    function computeClientPhoneticScore(targetText, spokenText, altText = "") {
      const cleanTarget = targetText.toLowerCase().replace(/[^a-z0-9' ]/g, '').split(/\s+/).filter(Boolean);
      const cleanSpoken = spokenText.toLowerCase().replace(/[^a-z0-9' ]/g, '').split(/\s+/).filter(Boolean);
      const altPool = altText.toLowerCase().replace(/[^a-z0-9' ]/g, '').split(/\s+/).filter(Boolean);
      const pairsMap = buildExamPairsMap();
      const spokenPool = [...cleanSpoken];

      if (cleanSpoken.length === 0 && altPool.length === 0) {
        return {
          success: true,
          score: 0,
          grade: 'Chưa nhận diện được chữ',
          engine: 'Hybrid Phonetic + WebAudio',
          spokenTranscript: '',
          wordsAnalysis: cleanTarget.map(word => ({
            word, status: 'warning', feedback: 'STT chưa bắt được chữ (hãy nói to, rõ 1–2s bằng Chrome/Edge).'
          })),
          generalAdvice: 'Trình duyệt chưa chuyển được giọng nói thành chữ. Hãy dùng Chrome/Edge, nói to rõ sát micro 1–2 giây rồi bấm Dừng.'
        };
      }

      let scoreSum = 0;
      let weightSum = 0;

      const analysis = cleanTarget.map(word => {
        const pair = pairsMap[word];
        const counter = pair ? pair.counter : null;
        const weight = pair ? 2 : 1;
        weightSum += weight;

        const exactIdx = spokenPool.indexOf(word);
        if (exactIdx !== -1) {
          spokenPool.splice(exactIdx, 1);
          scoreSum += 96 * weight;
          return { word, status: 'good', feedback: 'Phát âm chuẩn xác!' };
        }

        const homoIdx = spokenPool.findIndex(sw => sw !== counter && isClientHomophone(word, sw));
        if (homoIdx !== -1) {
          const hw = spokenPool.splice(homoIdx, 1)[0];
          scoreSum += 95 * weight;
          return { word, status: 'good', feedback: `Phát âm chuẩn xác! (Đồng âm với '${hw}')` };
        }

        if (counter) {
          const cIdx = spokenPool.indexOf(counter);
          if (cIdx !== -1) {
            spokenPool.splice(cIdx, 1);
            scoreSum += 30 * weight;
            return { word, status: 'error', feedback: `Đọc nhầm sang từ '${counter}'. Phân biệt rõ ${word} (${pair.ipa}) với ${counter}!` };
          }
        }

        const wPk = phoneticKeyClient(word);
        let bestIdx = -1, bestSim = 0;
        spokenPool.forEach((sw, i) => {
          if (counter && sw === counter) return;
          const sSim = strSimilarity(word, sw);
          const pSim = wPk ? strSimilarity(wPk, phoneticKeyClient(sw)) : 0;
          const sim = Math.max(sSim, pSim);
          if (sim > bestSim) { bestSim = sim; bestIdx = i; }
        });

        if (bestSim >= 0.80 && bestIdx !== -1) {
          const sw = spokenPool.splice(bestIdx, 1)[0];
          const s = Math.round(70 + (bestSim - 0.80) * 75);
          scoreSum += s * weight;
          return { word, status: 'warning', feedback: `Nghe gần đúng ('${sw}'). Chú ý âm đầu/âm đuôi.` };
        }

        if (altPool.includes(word) && !counter) {
          scoreSum += 82 * weight;
          return { word, status: 'good', feedback: 'Phát âm đúng (qua phương án phụ).' };
        }

        scoreSum += 0;
        return { word, status: 'error', feedback: 'Đọc sai hoặc bị nuốt mất từ này.' };
      });

      const extraPenalty = Math.min(15, spokenPool.length * 4);
      const score = Math.max(0, Math.round(scoreSum / Math.max(1, weightSum)) - extraPenalty);
      return {
        success: true,
        score: score,
        grade: score >= 90 ? 'Xuất Sắc (A+)' : (score >= 80 ? 'Giỏi (A)' : (score >= 70 ? 'Khá (B)' : (score >= 55 ? 'Trung Bình (C)' : 'Cần Luyện Lại (D)'))),
        engine: 'Hybrid Phonetic + WebAudio',
        spokenTranscript: spokenText,
        wordsAnalysis: analysis,
        generalAdvice: score >= 88 ? 'Phát âm rất chuẩn xác, phân biệt tốt các cặp âm tối thiểu!' : 'Bấm Nghe Mẫu (0.5x / 0.75x) để nghe kỹ khẩu hình và thu lại rõ ràng hơn.'
      };
    }

    async function evaluateWithClientHybrid(targetText, spokenText, altText, blob, sampleUrl) {
      const phon = computeClientPhoneticScore(targetText, spokenText, altText);
      const acoustic = await analyzeRecordedAudio(blob, sampleUrl);
      const accuracy = phon.score;

      let finalScore = 0;
      if (accuracy === 0) {
        finalScore = 0;
      } else if (accuracy < 60) {
        finalScore = accuracy;
      } else {
        finalScore = Math.round(accuracy * 0.85 + acoustic.clarity * 0.08 + acoustic.fluency * 0.07);
      }

      let grade = 'Cần Luyện Lại (D)';
      if (accuracy === 0) {
        grade = 'Chưa nhận diện chữ (Chỉ đo âm lượng/nhịp)';
      } else if (finalScore >= 90) {
        grade = 'Xuất Sắc (A+)';
      } else if (finalScore >= 80) {
        grade = 'Giỏi (A)';
      } else if (finalScore >= 70) {
        grade = 'Khá (B)';
      } else if (finalScore >= 55) {
        grade = 'Trung Bình (C)';
      }

      return {
        ...phon,
        score: finalScore,
        grade: grade,
        metrics: {
          accuracy: accuracy,
          clarity: acoustic.clarity,
          fluency: acoustic.fluency
        }
      };
    }

    function updateProgress() {
      const sentences = getCurrentSentenceList();
      let count = 0;
      sentences.forEach((s) => {
        const itemKey = getSentenceKeyFor(currentAudio, s);
        if (recordedChunksMap[itemKey]) count++;
      });
      const total = sentences.length;
      const pct = Math.round((count / Math.max(1, total)) * 100);
      const progTxt = document.getElementById('studio-progress-text');
      const progBar = document.getElementById('studio-progress-bar');
      if (progTxt) progTxt.innerText = `${count} / ${total} câu`;
      if (progBar) progBar.style.width = `${pct}%`;
    }

    // ========================================================
    // CLIENT-SIDE WEB AUDIO SPLICER (100% In-Browser Fallback)
    // Works flawlessly on Vercel, static servers & offline!
    // ========================================================

    async function spliceAudioOnClient(sentences, audioNum, speaker, silenceMs, trimSilence, normalize, autoFallback) {
      const AudioCtxClass = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtxClass) {
        throw new Error("Trình duyệt không hỗ trợ Web Audio API.");
      }
      const audioCtx = new AudioCtxClass();

      const decodedBuffers = [];

      for (let idx = 0; idx < sentences.length; idx++) {
        const s = sentences[idx];
        const itemKey = getSentenceKeyFor(audioNum, s);
        const rec = recordedChunksMap[itemKey];

        let arrayBuffer = null;

        // 1. If user recorded this sentence, read recorded blob / base64
        if (rec && rec.blob) {
          try {
            arrayBuffer = await rec.blob.arrayBuffer();
          } catch (e) {
            console.warn(`Could not read recorded blob for sentence ${idx + 1}:`, e);
          }
        } else if (rec && rec.blobUrl) {
          try {
            const resp = await fetch(rec.blobUrl);
            arrayBuffer = await resp.arrayBuffer();
          } catch (e) {
            console.warn(`Could not fetch blobUrl for sentence ${idx + 1}:`, e);
          }
        } else if (rec && rec.base64) {
          try {
            const b64 = rec.base64.includes(',') ? rec.base64.split(',')[1] : rec.base64;
            const bin = atob(b64);
            const bytes = new Uint8Array(bin.length);
            for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
            arrayBuffer = bytes.buffer;
          } catch (e) {
            console.warn(`Could not decode base64 for sentence ${idx + 1}:`, e);
          }
        }

        // 2. If unrecorded and autoFallback is on, use pre-generated native sample audio
        if (!arrayBuffer && autoFallback) {
          const sampleUrl = `sample_audio/audio_${audioNum}_spk_${s.speaker}_sent_${s.spkIdx}.mp3`;
          try {
            const resp = await fetch(sampleUrl);
            if (resp.ok) {
              arrayBuffer = await resp.arrayBuffer();
            }
          } catch (e) {
            console.warn(`Could not load sample audio ${sampleUrl}:`, e);
          }
        }

        // Decode audio data to AudioBuffer
        if (arrayBuffer) {
          try {
            const audioBuf = await audioCtx.decodeAudioData(arrayBuffer.slice(0));
            let processedBuf = audioBuf;

            // Silence trimming (Smart VAD)
            if (trimSilence) {
              processedBuf = trimSilenceAudioBuffer(audioCtx, processedBuf);
            }

            // Anti-click micro-fades (15ms)
            applyMicroFades(processedBuf);

            decodedBuffers.push(processedBuf);
          } catch (decErr) {
            console.warn(`Error decoding audio for sentence ${idx + 1}:`, decErr);
          }
        }
      }

      if (decodedBuffers.length === 0) {
        throw new Error("Không có đoạn âm thanh nào để ghép. Hãy thu ít nhất 1 câu hoặc bật tùy chọn bù giọng mẫu!");
      }

      // Concatenate all buffers using OfflineAudioContext
      const targetSampleRate = 44100;
      const silenceSamples = Math.round((silenceMs / 1000) * targetSampleRate);

      let totalSamples = 0;
      decodedBuffers.forEach((buf, i) => {
        const resampledLen = Math.round((buf.length / buf.sampleRate) * targetSampleRate);
        totalSamples += resampledLen;
        if (i < decodedBuffers.length - 1) {
          totalSamples += silenceSamples;
        }
      });

      const offlineCtx = new OfflineAudioContext(1, Math.max(1024, totalSamples), targetSampleRate);
      // Fill background with ultra-subtle warm room-tone (-65dB) so gaps never drop to dead digital 0
      const roomToneBuf = offlineCtx.createBuffer(1, Math.max(1024, totalSamples), targetSampleRate);
      const rtData = roomToneBuf.getChannelData(0);
      let b0 = 0, b1 = 0, b2 = 0;
      for (let i = 0; i < rtData.length; i++) {
        const white = Math.random() * 2 - 1;
        b0 = 0.99765 * b0 + white * 0.0990460;
        b1 = 0.96300 * b1 + white * 0.2965164;
        b2 = 0.57000 * b2 + white * 1.0526913;
        rtData[i] = (b0 + b1 + b2 + white * 0.1848) * 0.00012;
      }
      const rtSrc = offlineCtx.createBufferSource();
      rtSrc.buffer = roomToneBuf;
      rtSrc.connect(offlineCtx.destination);
      rtSrc.start(0);

      let currentOffsetSec = 0;

      decodedBuffers.forEach((buf, i) => {
        const src = offlineCtx.createBufferSource();
        src.buffer = buf;
        src.connect(offlineCtx.destination);
        src.start(currentOffsetSec);
        currentOffsetSec += buf.duration + (silenceMs / 1000);
      });

      const renderedBuffer = await offlineCtx.startRendering();

      // Peak Loudness Normalization
      if (normalize) {
        normalizeAudioBuffer(renderedBuffer);
      }

      // Convert to WAV Blob
      return audioBufferToWavBlob(renderedBuffer);
    }

    // Smart VAD silence trimming on client AudioBuffer (gentle threshold + 100ms pad to preserve soft endings)
    function trimSilenceAudioBuffer(ctx, buffer, threshold = 0.005, padSec = 0.10) {
      const data = buffer.getChannelData(0);
      const len = data.length;
      let start = 0;
      let end = len - 1;

      for (let i = 0; i < len; i++) {
        if (Math.abs(data[i]) > threshold) {
          start = i;
          break;
        }
      }

      for (let i = len - 1; i >= 0; i--) {
        if (Math.abs(data[i]) > threshold) {
          end = i;
          break;
        }
      }

      const padSamples = Math.round(padSec * buffer.sampleRate);
      start = Math.max(0, start - padSamples);
      end = Math.min(len - 1, end + padSamples);

      if (end <= start) return buffer;

      const trimmedLen = end - start + 1;
      const newBuf = ctx.createBuffer(buffer.numberOfChannels, trimmedLen, buffer.sampleRate);
      for (let ch = 0; ch < buffer.numberOfChannels; ch++) {
        const chData = buffer.getChannelData(ch);
        const subData = chData.subarray(start, end + 1);
        newBuf.copyToChannel(subData, ch);
      }
      return newBuf;
    }

    // Apply 15ms micro-fades at boundaries to eliminate click/pop noise
    function applyMicroFades(buffer, fadeSec = 0.015) {
      const fadeSamples = Math.min(Math.round(fadeSec * buffer.sampleRate), Math.floor(buffer.length / 2));
      if (fadeSamples <= 0) return;

      for (let ch = 0; ch < buffer.numberOfChannels; ch++) {
        const data = buffer.getChannelData(ch);
        for (let i = 0; i < fadeSamples; i++) {
          data[i] *= (i / fadeSamples);
        }
        const total = buffer.length;
        for (let i = 0; i < fadeSamples; i++) {
          data[total - 1 - i] *= (i / fadeSamples);
        }
      }
    }

    // Normalize audio volume peak to -1dB
    function normalizeAudioBuffer(buffer, targetPeak = 0.89) {
      let maxPeak = 0;
      for (let ch = 0; ch < buffer.numberOfChannels; ch++) {
        const data = buffer.getChannelData(ch);
        for (let i = 0; i < data.length; i++) {
          const abs = Math.abs(data[i]);
          if (abs > maxPeak) maxPeak = abs;
        }
      }

      if (maxPeak > 0 && maxPeak !== targetPeak) {
        const gain = targetPeak / maxPeak;
        for (let ch = 0; ch < buffer.numberOfChannels; ch++) {
          const data = buffer.getChannelData(ch);
          for (let i = 0; i < data.length; i++) {
            data[i] = Math.max(-1, Math.min(1, data[i] * gain));
          }
        }
      }
    }

    // Convert AudioBuffer to standard 16-bit PCM WAV Blob
    function audioBufferToWavBlob(buffer) {
      const numChannels = 1; // mono speech
      const sampleRate = buffer.sampleRate;
      const samples = buffer.getChannelData(0);
      const bitDepth = 16;
      const bytesPerSample = bitDepth / 8;
      const blockAlign = numChannels * bytesPerSample;
      const wavBuffer = new ArrayBuffer(44 + samples.length * bytesPerSample);
      const view = new DataView(wavBuffer);

      function writeStr(v, o, s) {
        for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i));
      }

      // RIFF chunk
      writeStr(view, 0, 'RIFF');
      view.setUint32(4, 36 + samples.length * bytesPerSample, true);
      writeStr(view, 8, 'WAVE');

      // fmt subchunk
      writeStr(view, 12, 'fmt ');
      view.setUint32(16, 16, true); // Subchunk1Size (16 for PCM)
      view.setUint16(20, 1, true);  // AudioFormat (1 for PCM)
      view.setUint16(22, numChannels, true);
      view.setUint32(24, sampleRate, true);
      view.setUint32(28, sampleRate * blockAlign, true);
      view.setUint16(32, blockAlign, true);
      view.setUint16(34, bitDepth, true);

      // data subchunk
      writeStr(view, 36, 'data');
      view.setUint32(40, samples.length * bytesPerSample, true);

      let offset = 44;
      for (let i = 0; i < samples.length; i++, offset += 2) {
        let s = Math.max(-1, Math.min(1, samples[i]));
        view.setInt16(offset, s < 0 ? s * 0x8000 : s * 0x7FFF, true);
      }

      return new Blob([wavBuffer], { type: 'audio/wav' });
    }

    // ========================================================
    // DUAL-MODE MERGE CONTROLLER
    // Tries Server (FFmpeg) -> Falls back to In-Browser Web Audio
    // ========================================================
    async function mergeRecordedSentences() {
      const sentences = getCurrentSentenceList();
      if (!sentences || sentences.length === 0) {
        showToast('warning', 'Chưa có câu thoại', 'Chưa tải được danh sách câu!');
        return;
      }

      const chkFallback = document.getElementById('chk-auto-fallback');
      const selSilence = document.getElementById('sel-silence-ms');
      const chkNoise = document.getElementById('chk-clean-noise');
      const chkTrim = document.getElementById('chk-trim-silence');
      const chkNorm = document.getElementById('chk-normalize');

      const autoFallback = chkFallback ? chkFallback.checked : false;
      const silenceMs = selSilence ? parseInt(selSilence.value) : 350;
      const cleanNoise = chkNoise ? chkNoise.checked : true;
      const trimSilence = chkTrim ? chkTrim.checked : true;
      const normalize = chkNorm ? chkNorm.checked : true;

      const mergeBtn = document.getElementById('btn-merge-all');
      const mergeLabel = document.getElementById('label-merge-btn');

      let recordedCount = 0;
      sentences.forEach((s) => {
        const itemKey = getSentenceKeyFor(currentAudio, s);
        const rec = recordedChunksMap[itemKey];
        if (rec && (rec.blob || rec.base64 || rec.blobUrl)) {
          recordedCount++;
        }
      });

      if (recordedCount === 0 && !autoFallback) {
        showToast('warning', 'Chưa thu âm', 'Vui lòng thu ít nhất 1 câu hoặc bật tùy chọn bù giọng mẫu!');
        return;
      }

      if (mergeBtn) mergeBtn.disabled = true;
      if (mergeLabel) mergeLabel.innerText = `ĐANG XỬ LÝ & CẮT GHÉP ${sentences.length} CÂU...`;

      const roleSuffix = currentSpeaker === 'all' ? 'Full' : `Speaker_${currentSpeaker}`;
      const roleLabel = currentSpeaker === 'all' ? 'Toàn Bài (Cả 2 Vai)' : `Speaker ${currentSpeaker}`;

      try {
        let finalAudioUrl = null;
        let finalFileName = `Bai_Nop_Audio_${currentAudio}_${roleSuffix}.wav`;
        let engineDesc = "";
        let serverHandled = false;

        // 1. Try server endpoint first (FFmpeg AI Filters if local Python server is running)
        try {
          let payloadSentences = [];
          sentences.forEach((s, idx) => {
            const itemKey = getSentenceKeyFor(currentAudio, s);
            const rec = recordedChunksMap[itemKey];
            if (rec && rec.base64) {
              payloadSentences.push({
                num: idx + 1,
                speaker: s.speaker,
                text: s.text,
                audioBase64: rec.base64,
                useFallbackTts: false
              });
            } else {
              payloadSentences.push({
                num: idx + 1,
                speaker: s.speaker,
                text: s.text,
                audioBase64: "",
                useFallbackTts: autoFallback
              });
            }
          });

          const res = await fetch('/api/voice/merge-sentences', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              audioNum: currentAudio,
              speaker: currentSpeaker,
              silenceMs: silenceMs,
              cleanNoise: cleanNoise,
              trimSilence: trimSilence,
              normalize: normalize,
              sentences: payloadSentences
            })
          });

          // Crucial check: only parse JSON if response is OK and header is application/json!
          const cType = res.headers.get('content-type') || '';
          if (res.ok && cType.includes('application/json')) {
            const data = await res.json();
            if (data.success && data.audioUrl) {
              finalAudioUrl = data.audioUrl + '?t=' + Date.now();
              finalFileName = data.fileName || `Bai_Nop_Audio_${currentAudio}_${roleSuffix}.mp3`;
              engineDesc = "Xử lý bằng FFmpeg AI Smart Filters (Server).";
              serverHandled = true;
            }
          }
        } catch (netErr) {
          console.warn("Server merge endpoint not available, falling back to Client Web Audio:", netErr);
        }

        // 2. If server didn't handle it (e.g. running on Vercel or offline), run Client Web Audio Splicer!
        if (!serverHandled) {
          if (mergeLabel) mergeLabel.innerText = `ĐANG GHÉP TRỰC TIẾP TRÊN TRÌNH DUYỆT (WEB AUDIO)...`;
          const clientBlob = await spliceAudioOnClient(
            sentences, currentAudio, currentSpeaker, silenceMs, trimSilence, normalize, autoFallback
          );
          finalAudioUrl = URL.createObjectURL(clientBlob);
          finalFileName = `Bai_Nop_Audio_${currentAudio}_${roleSuffix}.wav`;
          engineDesc = "Xử lý trực tiếp trên trình duyệt bằng Web Audio API (Chuẩn 16-bit PCM WAV).";
        }

        // 3. Render Output Card
        const card = document.getElementById('merged-result-card');
        const title = document.getElementById('merged-title-text');
        const player = document.getElementById('merged-audio-player');
        const dl = document.getElementById('merged-download-btn');
        const details = document.getElementById('merged-status-details');

        if (player) player.src = finalAudioUrl;
        if (dl) {
          dl.href = finalAudioUrl;
          dl.download = finalFileName;
        }

        const mergedTotal = autoFallback ? sentences.length : recordedCount;
        if (title) title.innerText = `Đã Ghép Xong Bài Nộp Audio ${currentAudio} - ${roleLabel}!`;
        if (details) details.innerText = `Đã ghép ${mergedTotal} câu (100% giọng thật: ${recordedCount} câu). ${engineDesc}`;

        if (card) {
          card.classList.remove('hidden');
          card.scrollIntoView({ behavior: 'smooth' });
        }
        if (player) player.play();

        showToast('success', 'Cắt ghép thành công', `Bài Nộp Audio ${currentAudio} đã hoàn tất và sẵn sàng tải về!`);

      } catch (e) {
        console.error("Merge error:", e);
        showToast('error', 'Lỗi cắt ghép', e.message || 'Không thể ghép âm thanh');
      } finally {
        if (mergeBtn) mergeBtn.disabled = false;
        if (mergeLabel) mergeLabel.innerText = "GHÉP THÀNH BÀI NỘP HOÀN CHỈNH (.MP3 / .WAV)";
      }
    }

    // Toast Notification System
    function showToast(type, title, message) {
      const container = document.getElementById('toast-container');
      if (!container) return;
      const toast = document.createElement('div');
      
      let borderClass = 'border-[#E5EAF1] bg-white text-[#172033]';
      let icon = '<i data-lucide="info" class="w-4 h-4 text-[#1D4ED8]"></i>';
      if (type === 'success') {
        borderClass = 'border-[#A6F4C5] bg-[#F0FDF4] text-[#16A36A]';
        icon = '<i data-lucide="check-circle" class="w-4 h-4 text-[#16A36A]"></i>';
      } else if (type === 'error') {
        borderClass = 'border-[#FECDCA] bg-[#FEF3F2] text-[#DC4545]';
        icon = '<i data-lucide="alert-circle" class="w-4 h-4 text-[#DC4545]"></i>';
      } else if (type === 'warning') {
        borderClass = 'border-[#FEDF89] bg-[#FFFAEB] text-[#E9A23B]';
        icon = '<i data-lucide="alert-triangle" class="w-4 h-4 text-[#E9A23B]"></i>';
      }

      toast.className = `p-4 rounded-xl border shadow-lg flex items-start gap-3 w-80 pointer-events-auto transition-all ${borderClass}`;
      toast.innerHTML = `
        <div class="shrink-0 mt-0.5">${icon}</div>
        <div class="flex-1 min-w-0">
          <div class="text-xs font-bold">${escapeHtml(title)}</div>
          <div class="text-[11px] text-[#667085] mt-0.5">${escapeHtml(message)}</div>
        </div>
      `;

      container.appendChild(toast);
      safeCreateIcons();

      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(10px)';
        setTimeout(() => toast.remove(), 300);
      }, 3500);
    }

    // ========================================================
    // ÔN THI CUỐI KÌ MODULE (6 BỘ ĐỀ x 3 PART)
    // ========================================================
    let examActiveRecorder = null;
    let examActiveIdx = null;
    let examRecTimer = null;
    let examRecSeconds = 0;
    let examStt = null;
    let examTranscript = "";

    function switchAppMode(mode) {
      currentAppMode = mode;
      stopSampleAudio();
      const examWs = document.getElementById('exam-workspace');
      const audioWs = document.getElementById('audio-workspace');
      const navExam = document.getElementById('nav-mode-exam');
      const navAudio = document.getElementById('nav-mode-audio');
      if (mode === 'exam') {
        if (examWs) examWs.classList.remove('hidden');
        if (audioWs) audioWs.classList.add('hidden');
        if (navExam) navExam.className = "flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#101D35] text-white shadow-sm flex items-center justify-center gap-2 transition-all";
        if (navAudio) navAudio.className = "flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#F8FAFC] text-[#475569] hover:text-[#101D35] hover:bg-[#F1F5F9] flex items-center justify-center gap-2 transition-all";
      } else {
        if (examWs) examWs.classList.add('hidden');
        if (audioWs) audioWs.classList.remove('hidden');
        if (navAudio) navAudio.className = "flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#101D35] text-white shadow-sm flex items-center justify-center gap-2 transition-all";
        if (navExam) navExam.className = "flex-1 py-3 px-4 rounded-xl text-sm font-bold bg-[#F8FAFC] text-[#475569] hover:text-[#101D35] hover:bg-[#F1F5F9] flex items-center justify-center gap-2 transition-all";
      }
      safeCreateIcons();
    }

    function renderExamSets() {
      const container = document.getElementById('exam-sets-list');
      if (!container) return;
      let html = '';
      for (let i = 1; i <= 6; i++) {
        const s = examDatabase[String(i)] || {};
        const isActive = i === currentExamSet;
        const p1c = (s.part_1 || []).length;
        const p2c = (s.part_2 || []).length;
        const p3c = (s.part_3 || []).length;
        html += `
          <button onclick="selectExamSet(${i})" id="tab-exam-set-${i}" class="py-2.5 px-3 rounded-xl text-xs font-bold ${isActive ? 'bg-[#101D35] text-white shadow-sm' : 'bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] hover:border-[#CBD5E1]'} text-left transition-all">
            <div class="font-extrabold text-sm">Bộ Đề 0${i}</div>
            <div class="text-[10px] ${isActive ? 'text-[#93C5FD]' : 'text-[#647085]'} truncate">${p1c} cặp • ${p2c} từ • ${p3c} câu</div>
          </button>
        `;
      }
      container.innerHTML = html;
      const cur = examDatabase[String(currentExamSet)];
      const badge = document.getElementById('exam-source-badge');
      if (badge && cur) badge.innerText = cur.source_papers || `Bộ Đề 0${currentExamSet}`;
    }

    function selectExamSet(setId) {
      currentExamSet = setId;
      stopSampleAudio();
      renderExamSets();
      renderExamItems();
    }

    function selectExamPart(partNum) {
      currentExamPart = partNum;
      [1, 2, 3].forEach(p => {
        const btn = document.getElementById(`tab-exam-part-${p}`);
        if (!btn) return;
        if (p === partNum) {
          btn.className = "px-3.5 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] text-white shadow-sm transition-all";
        } else {
          btn.className = "px-3.5 py-2 rounded-xl text-xs font-bold bg-white text-[#667085] border border-[#E5EAF1] hover:text-[#172033] transition-all";
        }
      });
      stopSampleAudio();
      renderExamItems();
    }

    function getExamItemList() {
      const s = examDatabase[String(currentExamSet)];
      if (!s) return [];
      return s[`part_${currentExamPart}`] || [];
    }

    function getExamTargetText(item) {
      if (currentExamPart === 1) return `${item.w1} ${item.w2}`;
      if (currentExamPart === 2) return item.word;
      return item.text || '';
    }

    function updateExamProgress() {
      const items = getExamItemList();
      let done = 0;
      let scoreSum = 0;
      let scoreCount = 0;
      items.forEach((_, idx) => {
        const k = `${currentExamSet}_p${currentExamPart}_${idx}`;
        const rec = examChunksMap[k];
        if (rec) {
          done++;
          if (rec.evalData && typeof rec.evalData.score === 'number') {
            scoreSum += rec.evalData.score;
            scoreCount++;
          }
        }
      });
      const pEl = document.getElementById('exam-progress-text');
      const aEl = document.getElementById('exam-avg-score');
      if (pEl) pEl.innerText = `${done} / ${items.length}`;
      if (aEl) aEl.innerText = scoreCount > 0 ? `${Math.round(scoreSum / scoreCount)}/100` : '--';
    }

    function renderExamItems() {
      const container = document.getElementById('exam-items-container');
      const mergeBtn = document.getElementById('btn-merge-exam-p3');
      if (mergeBtn) {
        if (currentExamPart === 3) mergeBtn.classList.remove('hidden');
        else mergeBtn.classList.add('hidden');
      }
      if (!container) return;

      const items = getExamItemList();
      let html = '';

      items.forEach((item, idx) => {
        const key = `${currentExamSet}_p${currentExamPart}_${idx}`;
        const rec = examChunksMap[key];
        const hasRec = Boolean(rec);

        let bodyHtml = '';
        if (currentExamPart === 1) {
          bodyHtml = `
            <div class="flex items-center gap-3 flex-wrap">
              <div class="px-3.5 py-2 rounded-xl bg-[#F8FAFC] border border-[#E2E8F0]">
                <span class="text-lg font-extrabold text-[#101D35]">${escapeHtml(item.w1)}</span>
                <span class="ml-1.5 text-xs font-mono text-[#1D4ED8] font-semibold">${escapeHtml(item.ipa1)}</span>
              </div>
              <span class="text-[#94A3B8] font-bold">↔</span>
              <div class="px-3.5 py-2 rounded-xl bg-[#F8FAFC] border border-[#E2E8F0]">
                <span class="text-lg font-extrabold text-[#101D35]">${escapeHtml(item.w2)}</span>
                <span class="ml-1.5 text-xs font-mono text-[#1D4ED8] font-semibold">${escapeHtml(item.ipa2)}</span>
              </div>
            </div>
          `;
        } else if (currentExamPart === 2) {
          bodyHtml = `
            <div class="space-y-1">
              <div class="flex items-baseline gap-2.5 flex-wrap">
                <span class="text-lg sm:text-xl font-extrabold text-[#101D35]">${escapeHtml(item.word)}</span>
                <span class="text-xs font-semibold text-[#647085]">(${escapeHtml(item.pos || 'word')})</span>
                <span class="text-xs sm:text-sm font-mono font-bold text-[#1D4ED8]">${escapeHtml(item.ipa)}</span>
              </div>
              <div class="text-xs sm:text-sm text-[#475569]">Nghĩa: <span class="font-semibold text-[#172033]">${escapeHtml(item.vi)}</span></div>
            </div>
          `;
        } else {
          bodyHtml = `
            <div class="space-y-1.5">
              <div class="inline-block px-2.5 py-0.5 rounded-md text-[11px] font-bold bg-[#EFF6FF] text-[#1D4ED8] border border-[#BFDBFE]">
                ${escapeHtml(item.speaker)}
              </div>
              <div class="text-base sm:text-lg font-bold text-[#172033] leading-relaxed">${escapeHtml(item.text)}</div>
              ${item.ipa ? `<div class="text-xs sm:text-sm text-[#1D4ED8] font-mono tracking-wider font-semibold">${escapeHtml(item.ipa)}</div>` : ''}
              ${item.vi_guide ? `
                <div class="px-3 py-1.5 rounded-xl bg-[#FFFBEB] border border-[#FDE68A] text-xs sm:text-sm text-[#92400E] font-semibold">
                  <span class="font-bold text-[#B45309]">🗣️ Ngữ điệu:</span> ${escapeHtml(item.vi_guide)}
                </div>
              ` : ''}
              <div class="text-xs text-[#667085] italic">${escapeHtml(item.vi)}</div>
            </div>
          `;
        }

        html += `
          <div id="exam-card-${idx}" class="bg-white border ${hasRec ? 'border-[#A6F4C5] bg-[#F0FDF4]/30' : 'border-[#E5EAF1]'} rounded-2xl p-5 shadow-sm space-y-3.5 transition-all">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <div class="flex items-center gap-2">
                <span class="px-2.5 py-1 rounded-lg text-xs font-bold ${hasRec ? 'bg-[#ECFDF3] text-[#16A36A] border border-[#A6F4C5]' : 'bg-[#F5F7FA] text-[#667085] border border-[#E5EAF1]'} font-mono">
                  #${idx + 1} / ${items.length}
                </span>
                <span id="exam-status-${idx}" class="text-xs font-semibold ${hasRec ? 'text-[#16A36A]' : 'text-[#667085]'}">
                  ${hasRec ? `✓ Đã thu (${rec.duration || 0}s)` : 'Chưa thu'}
                </span>
              </div>
              <div class="flex items-center gap-1.5">
                <button onclick="playExamSample(${idx}, currentPlaybackSpeed, this)" class="text-xs font-bold bg-[#EFF6FF] hover:bg-[#DBEAFE] text-[#1D4ED8] border border-[#BFDBFE] px-3 py-1.5 rounded-xl flex items-center gap-1.5 transition-all">
                  <i data-lucide="volume-2" class="w-3.5 h-3.5"></i>
                  <span>Nghe Mẫu (<span id="exam-speed-tag-${idx}">${currentPlaybackSpeed}x</span>)</span>
                </button>
                <div class="inline-flex rounded-lg border border-[#CBD5E1] bg-[#F8FAFC] p-0.5 text-[11px] font-bold">
                  <button onclick="playExamSample(${idx}, 0.5, this)" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white">0.5x</button>
                  <button onclick="playExamSample(${idx}, 0.75, this)" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white">0.75x</button>
                  <button onclick="playExamSample(${idx}, 1.0, this)" class="px-2 py-0.5 rounded text-[#475569] hover:text-[#1D4ED8] hover:bg-white">1.0x</button>
                </div>
              </div>
            </div>

            ${bodyHtml}

            <div class="pt-3 border-t border-[#F1F5F9] flex flex-wrap items-center justify-between gap-3">
              <div class="flex items-center gap-2 flex-wrap">
                <button onclick="toggleExamRecord(${idx})" id="exam-btn-rec-${idx}" class="px-4 py-2 rounded-xl text-xs font-bold ${hasRec ? 'bg-white border border-[#CBD5E1] text-[#172033] hover:bg-[#F8FAFC]' : 'bg-[#EF4444] hover:bg-[#DC2626] text-white'} flex items-center gap-1.5 shadow-sm transition-all">
                  <i data-lucide="mic" class="w-3.5 h-3.5 ${hasRec ? 'text-[#EF4444]' : 'text-white'}"></i>
                  <span id="exam-lbl-rec-${idx}">${hasRec ? 'Thu Lại' : 'Thu Âm'}</span>
                </button>
                <button onclick="evaluateExamItem(${idx})" id="exam-btn-eval-${idx}" class="${hasRec ? 'inline-flex' : 'hidden'} px-3.5 py-2 rounded-xl text-xs font-bold bg-[#1D4ED8] hover:bg-[#1E40AF] text-white items-center gap-1.5 shadow-sm transition-all">
                  <i data-lucide="target" class="w-3.5 h-3.5"></i>
                  <span>Chấm Điểm AI</span>
                </button>
              </div>
              <div id="exam-player-box-${idx}" class="${hasRec ? 'flex' : 'hidden'} items-center gap-2">
                <audio id="exam-audio-${idx}" controls src="${hasRec ? rec.blobUrl : ''}" class="h-8 max-w-[220px] rounded-lg"></audio>
              </div>
            </div>

            <div id="exam-eval-box-${idx}" class="${hasRec && rec.evalData ? '' : 'hidden'} p-4 rounded-xl border border-[#E5EAF1] bg-[#F8FAFC] space-y-3">
              ${hasRec && rec.evalData ? renderEvaluationHtml(rec.evalData) : ''}
            </div>
          </div>
        `;
      });

      container.innerHTML = html;
      safeCreateIcons();
      updateExamProgress();
    }

    function playExamSample(idx, speed, btnElement) {
      const items = getExamItemList();
      const item = items[idx];
      if (!item) return;
      const chosenSpeed = (typeof speed === 'number' && speed > 0) ? speed : currentPlaybackSpeed;
      stopSampleAudio();

      const samplePath = `sample_audio/exam/exam_${currentExamSet}_p${currentExamPart}_${idx}.mp3`;
      const audio = new Audio(samplePath);
      audio.playbackRate = chosenSpeed;
      currentSampleAudio = audio;
      if (btnElement) {
        currentActiveSampleBtn = btnElement;
        btnElement.classList.add('playing-pulse', 'ring-2', 'ring-[#1D4ED8]');
      }
      audio.onended = () => stopSampleAudio();
      audio.onerror = () => speakWebSpeech(getExamTargetText(item), chosenSpeed, btnElement);
      audio.play().catch(() => speakWebSpeech(getExamTargetText(item), chosenSpeed, btnElement));
    }

    async function toggleExamRecord(idx) {
      if (examActiveIdx !== null && examActiveIdx === idx) {
        if (examActiveRecorder && examActiveRecorder.state !== 'inactive') examActiveRecorder.stop();
        return;
      }
      if (examActiveIdx !== null && examActiveRecorder && examActiveRecorder.state !== 'inactive') {
        examActiveRecorder.stop();
      }

      try {
        examTranscript = "";
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        let options = MediaRecorder.isTypeSupported('audio/webm') ? { mimeType: 'audio/webm' } : { mimeType: 'audio/mp4' };
        examActiveRecorder = new MediaRecorder(stream, options);
        let chunks = [];

        let examAltTranscript = "";
        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRec) {
          try {
            examStt = new SpeechRec();
            examStt.lang = 'en-US';
            examStt.continuous = true;
            examStt.interimResults = true;
            examStt.maxAlternatives = 3;
            examStt.onresult = (e) => {
              let t = '';
              let alts = '';
              for (let i = 0; i < e.results.length; i++) {
                t += e.results[i][0].transcript + ' ';
                for (let k = 0; k < e.results[i].length; k++) {
                  alts += e.results[i][k].transcript + ' ';
                }
              }
              examTranscript = t.trim();
              examAltTranscript = alts.trim();
              const stEl = document.getElementById(`exam-status-${idx}`);
              if (stEl && examTranscript) {
                stEl.innerHTML = `<span class="text-[#1D4ED8] font-bold">🎙️ "${escapeHtml(examTranscript)}"</span>`;
              }
            };
            examStt.start();
          } catch (e) {}
        }

        examActiveRecorder.ondataavailable = (e) => { if (e.data.size > 0) chunks.push(e.data); };
        examActiveRecorder.onstop = async () => {
          clearInterval(examRecTimer);
          await stopSttAndFlush(examStt);
          examStt = null;
          stream.getTracks().forEach(t => t.stop());

          const blob = new Blob(chunks, { type: examActiveRecorder.mimeType || 'audio/webm' });
          const blobUrl = URL.createObjectURL(blob);
          const base64 = await blobToBase64(blob);
          const key = `${currentExamSet}_p${currentExamPart}_${idx}`;
          examChunksMap[key] = {
            blob, base64, blobUrl,
            duration: examRecSeconds,
            spokenText: examTranscript,
            altText: examAltTranscript
          };
          examActiveIdx = null;
          // Update ONLY this card in-place so the page NEVER jumps to top
          const card = document.getElementById(`exam-card-${idx}`);
          const btnRec = document.getElementById(`exam-btn-rec-${idx}`);
          const lblRec = document.getElementById(`exam-lbl-rec-${idx}`);
          const stEl = document.getElementById(`exam-status-${idx}`);
          const btnEval = document.getElementById(`exam-btn-eval-${idx}`);
          const playerBox = document.getElementById(`exam-player-box-${idx}`);
          const audioEl = document.getElementById(`exam-audio-${idx}`);
          if (card) card.className = "bg-white border border-[#A6F4C5] bg-[#F0FDF4]/30 rounded-2xl p-5 shadow-sm space-y-3.5 transition-all";
          if (btnRec) {
            btnRec.className = "px-4 py-2 rounded-xl text-xs font-bold bg-white border border-[#CBD5E1] text-[#172033] hover:bg-[#F8FAFC] flex items-center gap-1.5 shadow-sm transition-all";
            btnRec.innerHTML = `<i data-lucide="mic" class="w-3.5 h-3.5 text-[#EF4444]"></i><span id="exam-lbl-rec-${idx}">Thu Lại</span>`;
          }
          if (stEl) {
            stEl.className = "text-xs font-semibold text-[#16A36A]";
            stEl.innerText = `✓ Đã thu (${examRecSeconds}s)`;
          }
          if (btnEval) {
            btnEval.classList.remove('hidden');
            btnEval.classList.add('inline-flex');
          }
          if (playerBox && audioEl) {
            playerBox.classList.remove('hidden');
            playerBox.classList.add('flex');
            audioEl.src = blobUrl;
          }
          safeCreateIcons();
          updateExamProgress();
          showToast('success', 'Đã thu âm xong', `Mục #${idx + 1} (${examRecSeconds}s). Bấm "Chấm Điểm AI" để kiểm tra!`);
        };

        examActiveIdx = idx;
        examRecSeconds = 0;
        examActiveRecorder.start(200);
        const btn = document.getElementById(`exam-btn-rec-${idx}`);
        const lbl = document.getElementById(`exam-lbl-rec-${idx}`);
        if (btn) btn.className = "px-4 py-2 rounded-xl text-xs font-bold bg-[#172033] text-white flex items-center gap-1.5 shadow-sm recording-pulse";
        if (lbl) lbl.innerText = "Dừng Thu (0s)";
        examRecTimer = setInterval(() => {
          examRecSeconds++;
          if (lbl) lbl.innerText = `Dừng Thu (${examRecSeconds}s)`;
        }, 1000);
      } catch (err) {
        showToast('error', 'Không mở được Micro', 'Vui lòng cấp quyền Microphone cho trình duyệt.');
      }
    }

    async function evaluateExamItem(idx) {
      const items = getExamItemList();
      const item = items[idx];
      const key = `${currentExamSet}_p${currentExamPart}_${idx}`;
      const rec = examChunksMap[key];
      if (!item || !rec) return;

      const targetText = getExamTargetText(item);
      const btn = document.getElementById(`exam-btn-eval-${idx}`);
      const box = document.getElementById(`exam-eval-box-${idx}`);
      if (btn) { btn.disabled = true; btn.innerHTML = 'Đang chấm...'; }

      let finalRes = null;
      try {
        const res = await fetch('/api/voice/evaluate-sentence', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            targetText,
            spokenText: rec.spokenText || '',
            audioNum: currentExamSet,
            audioBase64: rec.base64
          })
        });
        if (res.ok && (res.headers.get('content-type') || '').includes('application/json')) {
          const data = await res.json();
          if (data && data.success) finalRes = data;
        }
      } catch (e) {}

      if (!finalRes) {
        const samplePath = `sample_audio/exam/exam_${currentExamSet}_p${currentExamPart}_${idx}.mp3`;
        finalRes = await evaluateWithClientHybrid(targetText, rec.spokenText || '', rec.altText || '', rec.blob, samplePath);
      }

      rec.evalData = finalRes;
      if (box) {
        box.innerHTML = renderEvaluationHtml(finalRes);
        box.classList.remove('hidden');
      }
      safeCreateIcons();
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = `<i data-lucide="target" class="w-3.5 h-3.5"></i><span>Chấm Điểm AI</span>`;
        safeCreateIcons();
      }
      updateExamProgress();
      showToast('info', `Kết quả: ${finalRes.score}/100`, finalRes.grade || '');
    }

    async function mergeExamPart3() {
      if (currentExamPart !== 3) return;
      const items = getExamItemList();
      const payload = [];
      let recCount = 0;
      items.forEach((item, idx) => {
        const key = `${currentExamSet}_p3_${idx}`;
        const rec = examChunksMap[key];
        if (rec && rec.base64) {
          recCount++;
          payload.push({ num: idx + 1, speaker: (idx % 2) + 1, text: item.text, audioBase64: rec.base64, useFallbackTts: false });
        }
      });
      if (recCount === 0) {
        showToast('warning', 'Chưa thu âm', 'Hãy thu ít nhất 1 câu trong Part 3 trước khi ghép!');
        return;
      }
      try {
        const res = await fetch('/api/voice/merge-sentences', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ audioNum: `OnThi_De${currentExamSet}`, speaker: 'all', silenceMs: 350, cleanNoise: true, trimSilence: true, normalize: true, sentences: payload })
        });
        if (res.ok && (res.headers.get('content-type') || '').includes('application/json')) {
          const data = await res.json();
          if (data.success && data.audioUrl) {
            const card = document.getElementById('exam-merged-card');
            const player = document.getElementById('exam-merged-player');
            const dl = document.getElementById('exam-merged-dl');
            const title = document.getElementById('exam-merged-title');
            if (player) player.src = data.audioUrl + '?t=' + Date.now();
            if (dl) { dl.href = data.audioUrl + '?t=' + Date.now(); dl.download = data.fileName || `OnThi_De${currentExamSet}_Part3.mp3`; }
            if (title) title.innerText = `Đã ghép ${recCount} câu Part 3 — Bộ Đề 0${currentExamSet}!`;
            if (card) card.classList.remove('hidden');
            if (player) player.play();
            return;
          }
        }
      } catch (e) {}
      showToast('error', 'Không ghép được', 'Hãy đảm bảo server cục bộ cổng 5180 đang chạy.');
    }

    // Explicitly bind all public functions to window for 100% inline onclick reliability
    window.switchAppMode = switchAppMode;
    window.selectExamSet = selectExamSet;
    window.selectExamPart = selectExamPart;
    window.playExamSample = playExamSample;
    window.toggleExamRecord = toggleExamRecord;
    window.evaluateExamItem = evaluateExamItem;
    window.mergeExamPart3 = mergeExamPart3;
    window.selectAudio = selectAudio;
    window.selectSpeaker = selectSpeaker;
    window.toggleSplitMode = toggleSplitMode;
    window.setGlobalSpeed = setGlobalSpeed;
    window.playNativeSample = playNativeSample;
    window.stopSampleAudio = stopSampleAudio;
    window.toggleRecord = toggleRecord;
    window.evaluateSentence = evaluateSentence;
    window.mergeRecordedSentences = mergeRecordedSentences;
    window.showToast = showToast;

    // Start App on Load
    document.addEventListener('DOMContentLoaded', () => {
      initApp();
    });
  </script>
</body>
</html>
"""

def generate_files():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Embed the scripts and exam JSON data directly into the HTML
    final_html = HTML_CONTENT.replace("__EMBEDDED_SCRIPTS_PLACEHOLDER__", SCRIPTS_JSON_DATA)
    final_html = final_html.replace("__EMBEDDED_EXAM_PLACEHOLDER__", EXAM_JSON_DATA)

    # 1. Write index.html (for Vercel and local root)
    index_path = os.path.join(base_dir, "index.html")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(final_html)
    print(f"Successfully generated {index_path} ({len(final_html)} bytes)")

    # 2. Write STUDIO_LUYEN_AM.html (local studio app)
    studio_path = os.path.join(base_dir, "STUDIO_LUYEN_AM.html")
    with open(studio_path, "w", encoding="utf-8") as f:
        f.write(final_html)
    print(f"Successfully generated {studio_path} ({len(final_html)} bytes)")

if __name__ == "__main__":
    generate_files()
