# -*- coding: utf-8 -*-
"""
evaluator.py - Hybrid AI Pronunciation Assessment Engine
Combines Beeknoee Cloud Audio/LLM API with Local High-Precision Phonetic Alignment
"""

import os
import re
import json
import difflib
import requests

# Beeknoee Gateway Config
DEFAULT_BEE_KEY = "sk-bee-9a4e3ae0de60aaab4298ad268bf3a66ef42e5e59ac4ccd7506750d71d80622ae"
BEE_BASE_URL = "https://platform.beeknoee.com/api/v1"
BEE_STT_MODEL = "whisper-large-v3-turbo"
BEE_EVAL_MODEL = "google/gemini-3.1-flash-lite"

# Minimal Pairs Knowledge Base for 5 Audios
MINIMAL_PAIRS_RULES = {
    1: {
        "focus": "Cặp âm /iː/ vs /ɪ/ và /e/ vs /æ/",
        "pairs": {
            "peel": {"counter": "pill", "sound": "/iː/", "advice": "Kéo dài âm /iː/, mở bè khóe miệng như đang mỉm cười."},
            "pill": {"counter": "peel", "sound": "/ɪ/", "advice": "Phát âm /ɪ/ ngắn, dứt khoát, thả lỏng môi."},
            "leave": {"counter": "live", "sound": "/iː/", "advice": "Kéo dài âm /iː/ trong 'leave', không đọc ngắn như 'live'."},
            "live": {"counter": "leave", "sound": "/lɪv/", "advice": "Đọc âm /ɪ/ ngắn và dứt khoát."},
            "leak": {"counter": "lick", "sound": "/liːk/", "advice": "Kéo dài âm /iː/ và bật âm đuôi /k/ rõ ràng."},
            "lick": {"counter": "leak", "sound": "/lɪk/", "advice": "Âm /ɪ/ ngắn, đầu lưỡi bật nhanh."},
            "sheep": {"counter": "ship", "sound": "/ʃiːp/", "advice": "Tròn môi âm /ʃ/ và kéo dài âm /iː/."},
            "ship": {"counter": "sheep", "sound": "/ʃɪp/", "advice": "Âm /ɪ/ ngắn, không kéo dài."},
            "bean": {"counter": "bin", "sound": "/biːn/", "advice": "Kéo dài âm /iː/, âm /n/ ngân nhẹ ở vòm họng."},
            "bin": {"counter": "bean", "sound": "/bɪn/", "advice": "Âm /ɪ/ ngắn, kết thúc nhanh ở âm /n/."},
            "pen": {"counter": "pan", "sound": "/pen/", "advice": "Âm /e/ mở miệng vừa phải, bật hơi âm /p/ nhẹ nhàng."},
            "pan": {"counter": "pen", "sound": "/pæn/", "advice": "Hạ thấp hàm dưới mở rộng miệng cho âm /æ/ bẹt."},
            "men": {"counter": "man", "sound": "/men/", "advice": "Âm /e/ gọn gàng, khẩu hình trung bình."},
            "man": {"counter": "men", "sound": "/mæn/", "advice": "Hạ hàm sâu hơn tạo âm /æ/ căng."}
        }
    },
    2: {
        "focus": "Cặp âm /ɑː/ vs /ʌ/ và /ɒ/ vs /ɔː/",
        "pairs": {
            "park": {"counter": "truck", "sound": "/pɑːk/", "advice": "Mở rộng họng, ngân sâu âm /ɑː/ dài."},
            "truck": {"counter": "park", "sound": "/trʌk/", "advice": "Âm /ʌ/ ngắn, bật nhanh từ cuống họng."},
            "barn": {"counter": "hut", "sound": "/bɑːn/", "advice": "Mở rộng miệng phát âm /ɑː/ trầm và dài."},
            "hut": {"counter": "barn", "sound": "/hʌt/", "advice": "Âm /ʌ/ ngắn dứt khoát."},
            "cod": {"counter": "cord", "sound": "/kɒd/", "advice": "Mở miệng tròn vừa, âm /ɒ/ ngắn."},
            "cord": {"counter": "cod", "sound": "/kɔːd/", "advice": "Tròn môi cong lưỡi nhẹ kéo dài âm /ɔː/."},
            "cap": {"counter": "cup", "sound": "/kæp/", "advice": "Hạ hàm rộng cho âm /æ/."},
            "cup": {"counter": "cap", "sound": "/kʌp/", "advice": "Âm /ʌ/ ngắn gọn, bật nhẹ âm /p/."}
        }
    },
    3: {
        "focus": "Cặp âm /uː/ vs /ʊ/ và /ɜː/ vs /ə/",
        "pairs": {
            "pool": {"counter": "pull", "sound": "/uː/", "advice": "Chu môi tròn nhỏ, kéo dài âm /uː/."},
            "pull": {"counter": "pool", "sound": "/ʊ/", "advice": "Môi hơi mở, âm /ʊ/ ngắn và thả lỏng."},
            "fool": {"counter": "full", "sound": "/fuːl/", "advice": "Răng trên chạm môi dưới cho âm /f/, ngân dài /uː/."},
            "full": {"counter": "fool", "sound": "/fʊl/", "advice": "Âm /ʊ/ phát âm nhanh dứt khoát."},
            "bird": {"counter": "bud", "sound": "/bɜːd/", "advice": "Môi hơi mở hờ, lưỡi nâng giữa vòm miệng ngân dài âm /ɜː/."},
            "worker": {"counter": "walker", "sound": "/ˈwɜːkə/", "advice": "Âm /ɜː/ cuộn lưỡi nhẹ, khác với /ɔː/ trong walker."}
        }
    },
    4: {
        "focus": "Nguyên âm đôi Diphthongs (/aɪ/, /eə/, /ɪə/, /əʊ/, /ɔɪ/)",
        "pairs": {
            "pie": {"counter": "pear", "sound": "/paɪ/", "advice": "Chuyển mượt mà từ /a/ sang /ɪ/."},
            "pear": {"counter": "pie", "sound": "/peə/", "advice": "Mở âm /e/ rồi lướt nhẹ về /ə/."},
            "pier": {"counter": "beer", "sound": "/pɪə/", "advice": "Bắt đầu bằng /ɪ/ lướt nhẹ sang /ə/, bật hơi /p/."},
            "bowl": {"counter": "boil", "sound": "/bəʊl/", "advice": "Âm /əʊ/ tròn môi dần, nâng cuống lưỡi ở âm /l/."}
        }
    },
    5: {
        "focus": "Cặp phụ âm bật hơi /p/-/b/, /t/-/d/, /tʃ/-/dʒ/, /ʃ/-/ʒ/",
        "pairs": {
            "choking": {"counter": "joking", "sound": "/tʃ/", "advice": "Âm vô thanh /tʃ/ bật hơi mạnh ở đầu lưỡi, không rung dây thanh."},
            "joking": {"counter": "choking", "sound": "/dʒ/", "advice": "Âm hữu thanh /dʒ/ rung dây thanh quản rõ ràng."},
            "cheap": {"counter": "Jeep", "sound": "/tʃiːp/", "advice": "Bật hơi gió mạnh cho /tʃ/, kéo dài /iː/."},
            "casual": {"counter": "shoe", "sound": "/ʒ/", "advice": "Rung lưỡi nhẹ cho âm /ʒ/ giữa hai nguyên âm."}
        }
    }
}

def _load_exam_pairs():
    """Load all minimal pairs and vocabulary IPAs from exam_data.json if present."""
    pairs = {}
    vocab_ipa = {}
    exam_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exam_data.json")
    if not os.path.exists(exam_path):
        return pairs, vocab_ipa
    try:
        with open(exam_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for sdata in data.values():
            for p in sdata.get("part_1", []):
                w1, w2 = p["w1"].lower(), p["w2"].lower()
                ipa1, ipa2 = p.get("ipa1", ""), p.get("ipa2", "")
                pairs[w1] = {
                    "counter": w2,
                    "sound": ipa1,
                    "advice": f"Phân biệt rõ {w1} ({ipa1}) với {w2} ({ipa2}). Chú ý độ dài nguyên âm và âm đầu/cuối."
                }
                pairs[w2] = {
                    "counter": w1,
                    "sound": ipa2,
                    "advice": f"Phân biệt rõ {w2} ({ipa2}) với {w1} ({ipa1}). Chú ý độ dài nguyên âm và âm đầu/cuối."
                }
            for v in sdata.get("part_2", []):
                vocab_ipa[v["word"].lower()] = v.get("ipa", "")
    except Exception:
        pass
    return pairs, vocab_ipa


EXAM_PAIRS_DICT, EXAM_VOCAB_IPA = _load_exam_pairs()


HOMOPHONE_GROUPS = [
    {"wait", "weight"}, {"sale", "sail"}, {"made", "maid"}, {"here", "hear"},
    {"our", "hour"}, {"by", "buy", "bye"}, {"two", "too", "to"}, {"for", "four"},
    {"see", "sea", "c"}, {"right", "write"}, {"no", "know"}, {"pear", "pair"},
    {"bear", "bare"}, {"wear", "where"}, {"sun", "son"}, {"one", "won"},
    {"red", "read"}, {"led", "lead"}, {"rode", "road"}, {"meet", "meat"},
    {"week", "weak"}, {"peace", "piece"}, {"steal", "steel"}, {"heal", "heel"},
    {"be", "bee"}, {"in", "inn"}, {"oh", "owe"}, {"so", "sew", "sow"},
    {"new", "knew"}, {"blew", "blue"}, {"threw", "through"}, {"wood", "would"},
    {"flour", "flower"}, {"brake", "break"}, {"tail", "tale"}, {"male", "mail"},
    {"pale", "pail"}, {"way", "weigh"}, {"hey", "hay"}, {"hi", "high"},
    {"eye", "i"}, {"you", "u"}, {"are", "r"}, {"why", "y"},
    {"bean", "been"}, {"cheque", "check"}, {"wok", "walk"}
]

HOMOPHONE_MAP = {}
for _grp in HOMOPHONE_GROUPS:
    for _w in _grp:
        HOMOPHONE_MAP[_w] = _grp


def is_homophone(w1, w2):
    return w1 in HOMOPHONE_MAP and w2 in HOMOPHONE_MAP[w1]


def phonetic_key(w):
    """Lightweight English phonetic normalizer for comparing pronunciation similarity."""
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w:
        return ""
    w = re.sub(r"^kn", "n", w)
    w = re.sub(r"^wr", "r", w)
    w = re.sub(r"^wh", "w", w)
    w = w.replace("ph", "f").replace("ck", "k").replace("qu", "kw")
    w = w.replace("ee", "i").replace("ea", "i").replace("oo", "u")
    w = w.replace("sh", "S").replace("ch", "C").replace("th", "T")
    w = re.sub(r"([a-z])\1+", r"\1", w)
    return w


def clean_word(w):
    return re.sub(r"[^a-zA-Z0-9']", "", w).lower()

def local_phonetic_evaluate(target_text, spoken_text, audio_num=1):
    """
    Local high-precision phonetic analysis when Beeknoee Cloud is offline/402.
    """
    target_tokens = [w for w in target_text.split() if clean_word(w)]
    spoken_tokens = [clean_word(w) for w in spoken_text.split() if clean_word(w)]

    rule_book = MINIMAL_PAIRS_RULES.get(int(audio_num) if str(audio_num).isdigit() else 1, MINIMAL_PAIRS_RULES[1])
    pairs_dict = {**EXAM_PAIRS_DICT, **rule_book.get("pairs", {})}

    words_analysis = []
    total_score_sum = 0
    total_weight = 0

    spoken_remaining = list(spoken_tokens)

    for orig_word in target_tokens:
        tw = clean_word(orig_word)
        is_pair = tw in pairs_dict
        pair_info = pairs_dict.get(tw, {})
        counter = pair_info.get("counter")
        word_ipa = pair_info.get("sound") or EXAM_VOCAB_IPA.get(tw, "")
        weight = 2.0 if is_pair else 1.0

        # Exact match or Homophone match (identical pronunciation!)
        if tw in spoken_remaining:
            spoken_remaining.remove(tw)
            words_analysis.append({
                "word": orig_word,
                "clean": tw,
                "status": "good",
                "score": 96,
                "ipa": word_ipa,
                "feedback": "Phát âm chuẩn xác!"
            })
            total_score_sum += 96 * weight
            total_weight += weight
            continue

        homo_match = next((sw for sw in spoken_remaining if is_homophone(tw, sw) and sw != counter), None)
        if homo_match:
            spoken_remaining.remove(homo_match)
            words_analysis.append({
                "word": orig_word,
                "clean": tw,
                "status": "good",
                "score": 95,
                "ipa": word_ipa,
                "feedback": f"Phát âm chuẩn xác! (Đồng âm với '{homo_match}')"
            })
            total_score_sum += 95 * weight
            total_weight += weight
            continue

        # Check minimal pair counter word (e.g. said 'pill' instead of 'peel')
        if counter and counter in spoken_remaining:
            spoken_remaining.remove(counter)
            advice = pair_info.get("advice", "Cần chú ý độ dài và khẩu hình.")
            words_analysis.append({
                "word": orig_word,
                "clean": tw,
                "status": "error",
                "score": 30,
                "ipa": word_ipa,
                "feedback": f"Đọc nhầm sang từ '{counter}'. {advice}"
            })
            total_score_sum += 30 * weight
            total_weight += weight
            continue

        # Phonetic or spelling near match (strict threshold >= 0.80, never match counter)
        tw_pk = phonetic_key(tw)
        best_sw = None
        best_sim = 0.0
        for sw in spoken_remaining:
            if counter and sw == counter:
                continue
            s_sim = difflib.SequenceMatcher(None, tw, sw).ratio()
            p_sim = difflib.SequenceMatcher(None, tw_pk, phonetic_key(sw)).ratio() if tw_pk else 0.0
            sim = max(s_sim, p_sim)
            if sim > best_sim:
                best_sim = sim
                best_sw = sw

        if best_sw and best_sim >= 0.80:
            spoken_remaining.remove(best_sw)
            score_est = int(70 + (best_sim - 0.80) * 75)
            words_analysis.append({
                "word": orig_word,
                "clean": tw,
                "status": "warning",
                "score": score_est,
                "ipa": word_ipa,
                "feedback": f"Nghe gần đúng ('{best_sw}'). Cần phát âm rõ âm đầu/âm đuôi."
            })
            total_score_sum += score_est * weight
            total_weight += weight
            continue

        # Missing word or pronounced completely differently
        words_analysis.append({
            "word": orig_word,
            "clean": tw,
            "status": "error",
            "score": 0,
            "ipa": word_ipa,
            "feedback": "Đọc sai hoặc bị nuốt mất từ này."
        })
        total_score_sum += 0 * weight
        total_weight += weight

    extra_penalty = min(15, len(spoken_remaining) * 4)
    overall_score = max(0, int(round(total_score_sum / max(1.0, total_weight))) - extra_penalty)

    if not spoken_tokens:
        overall_score = 0
        grade = "Chưa nhận diện được giọng"
        general_advice = "Trình duyệt chưa thu được lời nói (STT trống). Hãy kiểm tra micro, dùng Chrome/Edge và nói to rõ 1–2 giây trước khi bấm Dừng."
        for w in words_analysis:
            w["status"] = "warning"
            w["feedback"] = "Chưa nghe thấy từ này (STT trống)."
    elif overall_score >= 88:
        grade = "Xuất Sắc (A+)"
        general_advice = "Ngữ điệu và phát âm các cặp âm tối thiểu rất tốt!"
    elif overall_score >= 78:
        grade = "Rất Tốt (A)"
        general_advice = "Phát âm rõ ràng, nhịp điệu tự nhiên. Chú ý kéo dài hoặc ngắt ngắn một số nguyên âm trọng tâm."
    elif overall_score >= 65:
        grade = "Khá (B)"
        general_advice = "Cần mở khẩu hình rộng hơn và chú ý phân biệt các từ trong cặp âm tối thiểu."
    else:
        grade = "Cần Cải Thiện (C)"
        general_advice = "Hãy bấm nút 'Nghe Mẫu' (0.75x) để nghe kỹ lại trước khi bấm thu âm lại nhé."

    return {
        "success": True,
        "score": overall_score,
        "grade": grade,
        "engine": "Local Phonetic AI Engine (Chuẩn Âm Vị LACB)",
        "focusPair": rule_book.get("focus", ""),
        "wordsAnalysis": words_analysis,
        "generalAdvice": general_advice,
        "spokenTranscript": spoken_text if spoken_text else "",
        "beeknoeeStatus": "Hệ thống tự động sử dụng Local Phonetic Engine (Khi tài khoản Beeknoee có số dư sẽ tự động kích hoạt thêm Whisper Cloud STT)."
    }

def evaluate_with_beeknoee_cloud(audio_file_path, target_text, audio_num=1, api_key=None):
    """
    Attempt evaluation using Beeknoee Cloud API (Whisper STT + Gemini 3.1 LLM).
    Returns None if balance is 0 / 402 or offline, letting local engine handle it.
    """
    key = api_key or os.environ.get("BEE_API_KEY") or DEFAULT_BEE_KEY
    if not key or not os.path.exists(audio_file_path):
        return None

    headers = {"Authorization": f"Bearer {key}"}

    # Step 1: Transcribe using Beeknoee Whisper STT
    try:
        with open(audio_file_path, "rb") as f:
            files = {"file": ("audio.mp3", f, "audio/mpeg")}
            data = {"model": BEE_STT_MODEL, "language": "en"}
            resp_stt = requests.post(f"{BEE_BASE_URL}/audio/transcriptions", headers=headers, files=files, data=data, timeout=12)

        if resp_stt.status_code != 200:
            # Insufficient balance (402) or other error
            return None

        stt_result = resp_stt.json()
        spoken_text = stt_result.get("text", "").strip()
        if not spoken_text:
            return None

        # Step 2: Call Beeknoee LLM (Gemini 3.1 Flash Lite) for expert phonetic assessment
        system_prompt = (
            "You are a Senior English Phonetics Assessor for university students studying English Phonology. "
            "Evaluate the student's spoken transcription against the target sentence. "
            "Output JSON with keys: score (0-100 integer), grade (string), feedback (concise Vietnamese advice on mouth/tongue/vowel length)."
        )
        user_prompt = (
            f"Target sentence: \"{target_text}\"\n"
            f"Student said: \"{spoken_text}\"\n"
            f"Topic: Audio {audio_num} minimal pairs.\n"
            "Respond in valid JSON only."
        )

        resp_llm = requests.post(
            f"{BEE_BASE_URL}/chat/completions",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={
                "model": BEE_EVAL_MODEL,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.2,
                "max_tokens": 400
            },
            timeout=15
        )

        if resp_llm.status_code == 200:
            content = resp_llm.json()["choices"][0]["message"]["content"]
            json_match = re.search(r"\{.*\}", content, re.DOTALL)
            if json_match:
                parsed = json.loads(json_match.group(0))
                # Run local word alignment on top of Beeknoee STT text to get word tags
                local_res = local_phonetic_evaluate(target_text, spoken_text, audio_num)
                local_res["score"] = parsed.get("score", local_res["score"])
                local_res["grade"] = parsed.get("grade", local_res["grade"])
                local_res["generalAdvice"] = parsed.get("feedback", local_res["generalAdvice"])
                local_res["engine"] = "Beeknoee AI Cloud (Whisper Large v3 + Gemini 3.1 Flash Lite)"
                local_res["beeknoeeStatus"] = "Đã phân tích qua Beeknoee Cloud Gateway thành công!"
                return local_res

    except Exception:
        pass

    return None

