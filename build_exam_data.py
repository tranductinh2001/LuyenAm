# -*- coding: utf-8 -*-
"""
build_exam_data.py - Builds deduplicated Final Exam Review dataset (exam_data.json)
from `ôn luyện thi cuối kì.pptx` into 6 clean Exam Sets, each with 3 Parts:
  - Part 1: Minimal Pairs (Cặp từ tối thiểu)
  - Part 2: Vocabulary & Word Stress (Từ vựng & Trọng âm)
  - Part 3: Short Dialogue (Hội thoại đọc diễn cảm)
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXAM_DATA = {
    "1": {
        "id": 1,
        "title": "Bộ Đề 01: Karen & Kate (Cặp âm /e/-/ɪ/, /v/-/w/, /s/-/z/)",
        "source_papers": "Đề 01 & Đề 05 (đã lọc trùng)",
        "part_1": [
            {"w1": "dell", "ipa1": "/del/", "w2": "dill", "ipa2": "/dɪl/"},
            {"w1": "shack", "ipa1": "/ʃæk/", "w2": "shark", "ipa2": "/ʃɑːk/"},
            {"w1": "dough", "ipa1": "/dəʊ/", "w2": "door", "ipa2": "/dɔː/"},
            {"w1": "couch", "ipa1": "/kaʊtʃ/", "w2": "coach", "ipa2": "/kəʊtʃ/"},
            {"w1": "clef", "ipa1": "/klef/", "w2": "cliff", "ipa2": "/klɪf/"},
            {"w1": "gate", "ipa1": "/ɡeɪt/", "w2": "weight", "ipa2": "/weɪt/"},
            {"w1": "vine", "ipa1": "/vaɪn/", "w2": "wine", "ipa2": "/waɪn/"},
            {"w1": "tip", "ipa1": "/tɪp/", "w2": "whip", "ipa2": "/wɪp/"},
            {"w1": "vest", "ipa1": "/vest/", "w2": "west", "ipa2": "/west/"},
            {"w1": "bus", "ipa1": "/bʌs/", "w2": "buzz", "ipa2": "/bʌz/"}
        ],
        "part_2": [
            {"word": "attacker", "pos": "n", "ipa": "/əˈtækə/", "vi": "kẻ tấn công"},
            {"word": "case", "pos": "n", "ipa": "/keɪs/", "vi": "trường hợp"},
            {"word": "burglar", "pos": "n", "ipa": "/ˈbɜːɡlər/", "vi": "kẻ trộm"},
            {"word": "minister", "pos": "n", "ipa": "/ˈmɪnɪstə(r)/", "vi": "bộ trưởng"},
            {"word": "promptly", "pos": "adv", "ipa": "/ˈprɒmptli/", "vi": "mau lẹ, nhanh chóng"},
            {"word": "adequate", "pos": "adj", "ipa": "/ˈædɪkwət/", "vi": "đủ, đầy đủ"},
            {"word": "ambitious", "pos": "adj", "ipa": "/æmˈbɪʃəs/", "vi": "tham vọng, có hoài bão"},
            {"word": "mismatch", "pos": "v", "ipa": "/mɪsˈmætʃ/", "vi": "ghép đôi không xứng"},
            {"word": "mottled", "pos": "adj", "ipa": "/ˈmɒtld/", "vi": "lốm đốm, có vằn"},
            {"word": "preposterous", "pos": "adj", "ipa": "/prɪˈpɒstərəs/", "vi": "vô lý, ngược đời"},
            {"word": "ceremony", "pos": "n", "ipa": "/ˈser.ɪ.mə.ni/", "vi": "nghi lễ, nghi thức"},
            {"word": "challenge", "pos": "n", "ipa": "/ˈtʃæl.ɪndʒ/", "vi": "thử thách, thách thức"},
            {"word": "leadership", "pos": "n", "ipa": "/ˈliː.də.ʃɪp/", "vi": "khả năng lãnh đạo"},
            {"word": "obligation", "pos": "n", "ipa": "/ˌɒb.lɪˈɡeɪ.ʃən/", "vi": "nghĩa vụ, bổn phận"},
            {"word": "philosopher", "pos": "n", "ipa": "/fɪˈlɒs.ə.fər/", "vi": "nhà triết học, triết gia"}
        ],
        "part_3": [
            {"speaker": "Karen Cook", "text": "Would you like some cream in your coffee, Mrs. Clark?", "vi": "Cô có muốn thêm chút kem vào cà phê không, cô Clark?", "vi_guide": "Uút-du LÁIK xăm KRIIM in do KÓ-fi, MÍ-sịz KLAAK? ↗"},
            {"speaker": "Kate Clark", "text": "Call me Kate, Karen.", "vi": "Cứ gọi tôi là Kate đi, Karen.", "vi_guide": "KOOL mi KÊIT, KE-rần. ↘"},
            {"speaker": "Karen Cook", "text": "OK... Cream... Kate?", "vi": "Vâng... Kem nhé, Kate?", "vi_guide": "Ôu-KÊI... KRIIM... KÊIT? ↗"},
            {"speaker": "Kate Clark", "text": "No thanks, Karen. But I'd like a little milk. Thanks.", "vi": "Không cần đâu, Karen. Nhưng tôi muốn một ít sữa. Cảm ơn.", "vi_guide": "NÂU THANHKS, KE-rần. ↘ | Bớt aid LÁIK ơ lí-tồ MIUK. ↘ | THANHKS. ↘"},
            {"speaker": "Karen Cook", "text": "Would you like some little cream cakes, Kate?", "vi": "Chị có muốn ăn vài chiếc bánh kem nhỏ không, Kate?", "vi_guide": "Uút-du LÁIK xăm lí-tồ KRIIM KÊIKS, KÊIT? ↗"},
            {"speaker": "Kate Clark", "text": "Thank you. Did you make them?", "vi": "Cảm ơn chị. Chị tự làm đấy à?", "vi_guide": "THANH-kiu. ↘ | Đít-du MÊIK đờm? ↗"},
            {"speaker": "Karen Cook", "text": "Yes. Take two. Here's a cake fork, and here's a...", "vi": "Vâng. Lấy hai cái đi. Đây là nĩa ăn bánh, còn đây là...", "vi_guide": "IÉT. ↘ | TÊIK TUU. ↘ | Hiaz-ơ KÊIK FOOK, ən hiaz-ơ... ↘"},
            {"speaker": "Kate Clark", "text": "Excuse me, Karen. But what's that next to your bookshelf? Is it a clock?", "vi": "Xin lỗi Karen. Cái gì ở cạnh giá sách kia thế? Có phải cái đồng hồ không?", "vi_guide": "Ik-SKIU-z mi, KE-rần. ↘ | Bớt uóts ĐÁT nékst tơ do BÚK-seo? ↘ | Iz-ịt-ơ KLÓK? ↗"}
        ]
    },
    "2": {
        "id": 2,
        "title": "Bộ Đề 02: Chọn Món Sandwich (Cặp âm /ɪ/-/iː/, /k/-/g/, /tʃ/-/dʒ/)",
        "source_papers": "Đề 02 & Đề 06 (đã lọc trùng)",
        "part_1": [
            {"w1": "ship", "ipa1": "/ʃɪp/", "w2": "sheep", "ipa2": "/ʃiːp/"},
            {"w1": "come", "ipa1": "/kʌm/", "w2": "calm", "ipa2": "/kɑːm/"},
            {"w1": "pull", "ipa1": "/pʊl/", "w2": "pool", "ipa2": "/puːl/"},
            {"w1": "bad", "ipa1": "/bæd/", "w2": "bed", "ipa2": "/bed/"},
            {"w1": "so", "ipa1": "/səʊ/", "w2": "saw", "ipa2": "/sɔː/"},
            {"w1": "coat", "ipa1": "/kəʊt/", "w2": "goat", "ipa2": "/ɡəʊt/"},
            {"w1": "trunk", "ipa1": "/trʌŋk/", "w2": "drunk", "ipa2": "/drʌŋk/"},
            {"w1": "ban", "ipa1": "/bæn/", "w2": "van", "ipa2": "/væn/"},
            {"w1": "first", "ipa1": "/ˈfɜːst/", "w2": "thirst", "ipa2": "/θɜːst/"},
            {"w1": "cheap", "ipa1": "/tʃiːp/", "w2": "jeep", "ipa2": "/dʒiːp/"}
        ],
        "part_2": [
            {"word": "cough", "pos": "v", "ipa": "/kɒf/", "vi": "ho"},
            {"word": "trainer", "pos": "n", "ipa": "/ˈtreɪ.nər/", "vi": "người huấn luyện"},
            {"word": "block", "pos": "n", "ipa": "/blɒk/", "vi": "tòa nhà, khối"},
            {"word": "contest", "pos": "n", "ipa": "/ˈkɒntest/", "vi": "cuộc thi"},
            {"word": "district", "pos": "n", "ipa": "/ˈdɪstrɪkt/", "vi": "quận, huyện, khu vực"},
            {"word": "govern", "pos": "v", "ipa": "/ˈɡʌv.ən/", "vi": "quản lý, cai quản"},
            {"word": "landscape", "pos": "n", "ipa": "/ˈlændskeɪp/", "vi": "phong cảnh"},
            {"word": "disturb", "pos": "v", "ipa": "/dɪˈstɜːb/", "vi": "làm phiền"},
            {"word": "flesh", "pos": "n", "ipa": "/fleʃ/", "vi": "thịt, xác thịt"},
            {"word": "wealthy", "pos": "adj", "ipa": "/ˈwelθi/", "vi": "giàu có"},
            {"word": "accommodation", "pos": "n", "ipa": "/əˌkɒməˈdeɪʃən/", "vi": "nhà nghỉ, chỗ ở"},
            {"word": "achievement", "pos": "n", "ipa": "/əˈtʃiːvmənt/", "vi": "thành tựu, sự đạt được"},
            {"word": "overall", "pos": "adj", "ipa": "/ˌəʊvərˈɔːl/", "vi": "tổng thể"}
        ],
        "part_3": [
            {"speaker": "Christina", "text": "What would you like to eat, Peter? The cheese sandwiches are the cheapest.", "vi": "Cậu muốn ăn gì, Peter? Bánh mì kẹp phô mai là rẻ nhất đấy.", "vi_guide": "Uót uút-du LÁIK tơ IIT, PI-tơ? ↘ | Đơ CHIIZ XÁN-uých-ịz a đơ CHII-pịst. ↘"},
            {"speaker": "Peter", "text": "Er... mmm... oh, a cheese sandwich, please, Christina.", "vi": "Ờ... ừm... cho tớ một bánh mì phô mai nhé, Christina.", "vi_guide": "Ơ... ừm... ôu, ơ CHIIZ XÁN-uých, PLIIZ, Krít-STII-nơ. ↘"},
            {"speaker": "Christina", "text": "Cheese... mmm... Janine? Would you like a beef sandwich or a cheese sandwich?", "vi": "Phô mai... ừm... Janine? Cậu muốn bánh mì thịt bò hay phô mai?", "vi_guide": "CHIIZ... ừm... Giơ-NIIN? ↗ | Uút-du LÁIK ơ BIIF XÁN-uých or ơ CHIIZ XÁN-uých? ↗"},
            {"speaker": "Janine", "text": "A cheese sandwich, please.", "vi": "Cho tớ một bánh mì phô mai nhé.", "vi_guide": "Ơ CHIIZ XÁN-uých, PLIIZ. ↘"},
            {"speaker": "Peter", "text": "What about you, Christina? Would you like cheese or beef?", "vi": "Còn cậu thì sao, Christina? Cậu chọn phô mai hay thịt bò?", "vi_guide": "Uót-ơ-BAO IU, Krít-STII-nơ? ↘ | Uút-du LÁIK CHIIZ or BIIF? ↗"},
            {"speaker": "Waitress", "text": "Are you all ready to order? What would you like to eat?", "vi": "Quý khách đã sẵn sàng gọi món chưa ạ? Quý khách dùng gì ạ?", "vi_guide": "A iu OOL RÉ-đi tơ OO-đơ? ↗ | Uót uút-du LÁIK tơ IIT? ↘"}
        ]
    },
    "3": {
        "id": 3,
        "title": "Bộ Đề 03: Gọi Món & Trà (Cặp âm /n/-/m/, /p/-/f/, /e/-/ɜː/)",
        "source_papers": "Đề 03 & Đề 08 (đã lọc trùng)",
        "part_1": [
            {"w1": "name", "ipa1": "/neɪm/", "w2": "mane", "ipa2": "/meɪn/"},
            {"w1": "boss", "ipa1": "/bɒs/", "w2": "loss", "ipa2": "/lɒs/"},
            {"w1": "pork", "ipa1": "/pɔːk/", "w2": "fork", "ipa2": "/fɔːk/"},
            {"w1": "train", "ipa1": "/treɪn/", "w2": "drain", "ipa2": "/dreɪn/"},
            {"w1": "jeer", "ipa1": "/dʒɪər/", "w2": "year", "ipa2": "/jɪər/"},
            {"w1": "all", "ipa1": "/ɔːl/", "w2": "oil", "ipa2": "/ɔɪl/"},
            {"w1": "car", "ipa1": "/kɑːr/", "w2": "cow", "ipa2": "/kaʊ/"},
            {"w1": "sell", "ipa1": "/sel/", "w2": "sale", "ipa2": "/seɪl/"},
            {"w1": "ten", "ipa1": "/ten/", "w2": "turn", "ipa2": "/tɜːn/"},
            {"w1": "grin", "ipa1": "/ɡrɪn/", "w2": "green", "ipa2": "/ɡriːn/"},
            {"w1": "get", "ipa1": "/ɡet/", "w2": "gate", "ipa2": "/ɡeɪt/"}
        ],
        "part_2": [
            {"word": "admission", "pos": "n", "ipa": "/ədˈmɪʃ.ən/", "vi": "sự nhập học"},
            {"word": "curriculum", "pos": "n", "ipa": "/kəˈrɪk.jə.ləm/", "vi": "chương trình học"},
            {"word": "exhibition", "pos": "n", "ipa": "/ˌek.sɪˈbɪʃ.ən/", "vi": "buổi triển lãm"},
            {"word": "patient", "pos": "n", "ipa": "/ˈpeɪʃnt/", "vi": "bệnh nhân, người bệnh"},
            {"word": "outline", "pos": "n", "ipa": "/ˈaʊtlaɪn/", "vi": "tóm tắt, dàn ý"},
            {"word": "recover", "pos": "v", "ipa": "/rɪˈkʌvə(r)/", "vi": "hồi phục"},
            {"word": "outcome", "pos": "n", "ipa": "/ˈaʊtkʌm/", "vi": "kết quả"},
            {"word": "physically", "pos": "adv", "ipa": "/ˈfɪzɪkli/", "vi": "về mặt thể chất"},
            {"word": "aspiration", "pos": "n", "ipa": "/ˌæspəˈreɪʃn/", "vi": "nguyện vọng, khát khao"},
            {"word": "cousin", "pos": "n", "ipa": "/ˈkʌzn/", "vi": "anh em họ"},
            {"word": "retire", "pos": "v", "ipa": "/rɪˈtaɪə(r)/", "vi": "nghỉ hưu"},
            {"word": "qualification", "pos": "n", "ipa": "/ˌkwɒlɪfɪˈkeɪʃn/", "vi": "bằng cấp"},
            {"word": "earthquake", "pos": "n", "ipa": "/ˈɜːθkweɪk/", "vi": "động đất"},
            {"word": "helicopter", "pos": "n", "ipa": "/ˈhelɪkɒptə(r)/", "vi": "máy bay trực thăng"},
            {"word": "aluminium", "pos": "n", "ipa": "/ˌæləˈmɪnɪəm/", "vi": "kim loại nhôm"}
        ],
        "part_3": [
            {"speaker": "Christina", "text": "Er, we'll have one beef sandwich, two cheese sandwiches and, mmm, tea for me.", "vi": "Ờ, chúng tôi lấy một bánh mì thịt bò, hai bánh mì phô mai và... ừm, trà cho tôi nhé.", "vi_guide": "Ơ, uiu hơv UĂN BIIF XÁN-uých, ↗ TUU CHIIZ XÁN-uých-ịz ən, ừm, TII pho MII. ↘"},
            {"speaker": "Janine", "text": "Tea for me too, please.", "vi": "Cho tôi một trà nữa nhé.", "vi_guide": "TII pho MII TUU, PLIIZ. ↘"},
            {"speaker": "Peter", "text": "Yes, make that three teas, please.", "vi": "Vâng, cho thành ba ly trà luôn ạ.", "vi_guide": "IÉT, mêik đát RII TIIZ, PLIIZ. ↘"},
            {"speaker": "Waitress", "text": "One beef sandwich, two cheese sandwiches and three teas.", "vi": "Một bánh mì thịt bò, hai bánh mì phô mai và ba trà ạ.", "vi_guide": "UĂN BIIF XÁN-uých, ↗ TUU CHIIZ XÁN-uých-ịz ən RII TIIZ. ↘"}
        ]
    },
    "4": {
        "id": 4,
        "title": "Bộ Đề 04: Liên Hoan Phim (Cặp âm /f/-/θ/, /l/-/r/, /p/-/b/)",
        "source_papers": "Đề 04 & Đề 05-Part 3 (đã lọc trùng)",
        "part_1": [
            {"w1": "skim", "ipa1": "/skɪm/", "w2": "scheme", "ipa2": "/skiːm/"},
            {"w1": "put", "ipa1": "/pʊt/", "w2": "pot", "ipa2": "/pɒt/"},
            {"w1": "dose", "ipa1": "/dəʊs/", "w2": "dowse", "ipa2": "/daʊz/"},
            {"w1": "well", "ipa1": "/wel/", "w2": "whale", "ipa2": "/weɪl/"},
            {"w1": "tramp", "ipa1": "/træmp/", "w2": "trump", "ipa2": "/trʌmp/"},
            {"w1": "hope", "ipa1": "/həʊp/", "w2": "rope", "ipa2": "/rəʊp/"},
            {"w1": "fin", "ipa1": "/fɪn/", "w2": "thin", "ipa2": "/θɪn/"},
            {"w1": "jack", "ipa1": "/dʒæk/", "w2": "yack", "ipa2": "/jæk/"},
            {"w1": "led", "ipa1": "/led/", "w2": "red", "ipa2": "/red/"},
            {"w1": "poppy", "ipa1": "/ˈpɒpi/", "w2": "bobby", "ipa2": "/ˈbɒbi/"}
        ],
        "part_2": [
            {"word": "cabbage", "pos": "n", "ipa": "/ˈkæb.ɪdʒ/", "vi": "bắp cải"},
            {"word": "tasty", "pos": "adj", "ipa": "/ˈteɪ.sti/", "vi": "ngon"},
            {"word": "examiner", "pos": "n", "ipa": "/ɪɡˈzæm.ɪ.nər/", "vi": "người chấm thi"},
            {"word": "found", "pos": "v", "ipa": "/faʊnd/", "vi": "sáng lập"},
            {"word": "mass", "pos": "n", "ipa": "/mæs/", "vi": "khối lượng"},
            {"word": "numerous", "pos": "adj", "ipa": "/ˈnjuːmərəs/", "vi": "nhiều"},
            {"word": "relevant", "pos": "adj", "ipa": "/ˈreləvənt/", "vi": "liên quan"},
            {"word": "adjustment", "pos": "n", "ipa": "/əˈdʒʌstmənt/", "vi": "sự điều chỉnh"},
            {"word": "destination", "pos": "n", "ipa": "/ˌdes.tɪˈneɪ.ʃən/", "vi": "điểm đến"},
            {"word": "abuse", "pos": "v", "ipa": "/əˈbjuːz/", "vi": "lạm dụng"}
        ],
        "part_3": [
            {"speaker": "Bill", "text": "Good evening, Mrs Lee.", "vi": "Chào buổi tối, cô Lee.", "vi_guide": "Gút IIV-ninh, MÍ-sịz LII. ↘"},
            {"speaker": "Gina", "text": "Is Kim in?", "vi": "Kim có ở nhà không ạ?", "vi_guide": "Iz KIM IN? ↗"},
            {"speaker": "Bill", "text": "Is he coming to the cinema, Mrs Lee? It's the Children's Film Festival.", "vi": "Cậu ấy có đi xem phim không cô Lee? Hôm nay là Liên hoan phim Thiếu nhi đấy ạ.", "vi_guide": "Iz hi KĂ-minh tơ đơ XÍ-nơ-mơ, MÍ-sịz LII? ↗ | Íts đơ CHIU-đrầnz FIUM FÉ-stì-vồ. ↘"},
            {"speaker": "Mrs Lee", "text": "Kim's ill.", "vi": "Kim bị ốm rồi.", "vi_guide": "KIMZ IU. ↘"},
            {"speaker": "Bill", "text": "Here he is!", "vi": "Cậu ấy đây rồi!", "vi_guide": "HIA hi IZ! ↘"},
            {"speaker": "Gina", "text": "Hi, Kim!", "vi": "Chào Kim!", "vi_guide": "HAI, KIM! ↘"},
            {"speaker": "Kim", "text": "Hi, Gina! Hi, Bill!", "vi": "Chào Gina! Chào Bill!", "vi_guide": "HAI, GI-nơ! ↘ | HAI, BIU! ↘"},
            {"speaker": "Mrs Lee", "text": "Listen, Kim.", "vi": "Nghe mẹ nói này, Kim.", "vi_guide": "LÍ-sần, KIM. ↘"}
        ]
    },
    "5": {
        "id": 5,
        "title": "Bộ Đề 05: Kỳ Nghỉ Nam Mỹ (Cặp âm /ɪ/-/iː/, /s/-/ʃ/, /θ/-/z/)",
        "source_papers": "Đề 09 & Đề 07 (đã lọc trùng)",
        "part_1": [
            {"w1": "slit", "ipa1": "/slɪt/", "w2": "sleet", "ipa2": "/sliːt/"},
            {"w1": "bay", "ipa1": "/beɪ/", "w2": "buy", "ipa2": "/baɪ/"},
            {"w1": "fast", "ipa1": "/fɑːst/", "w2": "first", "ipa2": "/fɜːst/"},
            {"w1": "tech", "ipa1": "/tek/", "w2": "take", "ipa2": "/teɪk/"},
            {"w1": "near", "ipa1": "/nɪə/", "w2": "year", "ipa2": "/jɪə/"},
            {"w1": "save", "ipa1": "/seɪv/", "w2": "shave", "ipa2": "/ʃeɪv/"},
            {"w1": "teeth", "ipa1": "/tiːθ/", "w2": "tease", "ipa2": "/tiːz/"},
            {"w1": "hatch", "ipa1": "/hætʃ/", "w2": "hat", "ipa2": "/hæt/"},
            {"w1": "book", "ipa1": "/bʊk/", "w2": "look", "ipa2": "/lʊk/"},
            {"w1": "send", "ipa1": "/send/", "w2": "sand", "ipa2": "/sænd/"},
            {"w1": "choke", "ipa1": "/tʃəʊk/", "w2": "chalk", "ipa2": "/tʃɔːk/"},
            {"w1": "drew", "ipa1": "/druː/", "w2": "draw", "ipa2": "/drɔː/"},
            {"w1": "warm", "ipa1": "/wɔːm/", "w2": "worm", "ipa2": "/wɜːm/"},
            {"w1": "deaf", "ipa1": "/def/", "w2": "death", "ipa2": "/deθ/"},
            {"w1": "stage", "ipa1": "/steɪdʒ/", "w2": "stays", "ipa2": "/steɪz/"},
            {"w1": "collect", "ipa1": "/kəˈlekt/", "w2": "correct", "ipa2": "/kəˈrekt/"}
        ],
        "part_2": [
            {"word": "festival", "pos": "n", "ipa": "/ˈfestɪvl/", "vi": "lễ hội"},
            {"word": "unfriendly", "pos": "adj", "ipa": "/ʌnˈfrendli/", "vi": "không thân thiện"},
            {"word": "anniversary", "pos": "n", "ipa": "/ˌænɪˈvɜːsəri/", "vi": "ngày kỷ niệm"},
            {"word": "editor", "pos": "n", "ipa": "/ˈedɪtə(r)/", "vi": "người biên tập"},
            {"word": "nightmare", "pos": "n", "ipa": "/ˈnaɪtmeə(r)/", "vi": "ác mộng"},
            {"word": "declaration", "pos": "n", "ipa": "/ˌdekləˈreɪʃn/", "vi": "sự tuyên bố"},
            {"word": "effectiveness", "pos": "n", "ipa": "/ɪˈfektɪvnəs/", "vi": "hiệu quả"},
            {"word": "thankfully", "pos": "adv", "ipa": "/ˈθæŋkfəli/", "vi": "thật may mắn, biết ơn"},
            {"word": "assistant", "pos": "n", "ipa": "/əˈsɪstənt/", "vi": "trợ lý, phụ tá"},
            {"word": "business", "pos": "n", "ipa": "/ˈbɪznəs/", "vi": "việc kinh doanh"},
            {"word": "career", "pos": "n", "ipa": "/kəˈrɪə(r)/", "vi": "sự nghiệp"},
            {"word": "voyage", "pos": "n", "ipa": "/ˈvɔɪɪdʒ/", "vi": "hành trình"},
            {"word": "veteran", "pos": "n", "ipa": "/ˈvetərən/", "vi": "cựu chiến binh"},
            {"word": "art gallery", "pos": "n", "ipa": "/ˈɑːt ɡæləri/", "vi": "phòng trưng bày nghệ thuật"},
            {"word": "examination", "pos": "n", "ipa": "/ɪɡˌzæmɪˈneɪʃn/", "vi": "sự khảo sát, kỳ thi"}
        ],
        "part_3": [
            {"speaker": "Eddie", "text": "Help yourself to Mexican food, Adele. It's on the kitchen bench.", "vi": "Tự nhiên dùng đồ ăn Mexico nhé, Adele. Nó ở trên bàn bếp ấy.", "vi_guide": "HÉLP do-XEO tơ MÉK-xì-kần FUUD, ơ-ĐEO. ↘ | Íts on đơ KÍ-chần BENCH. ↘"},
            {"speaker": "Emily", "text": "And there's French bread on the shelf.", "vi": "Và có bánh mì Pháp trên kệ nữa.", "vi_guide": "An đez FRENCH BRÉT on đơ SEO-f. ↘"},
            {"speaker": "Ben", "text": "Can I get you a drink, Adele?", "vi": "Tớ lấy cho cậu một ly nước nhé, Adele?", "vi_guide": "Kən-ai GÉT-iu ơ ĐRINK, ơ-ĐEO? ↗"},
            {"speaker": "Adele", "text": "Yes, thanks, Ben. Some lemonade with a bit of ice in it.", "vi": "Ừ, cảm ơn Ben. Cho tớ nước chanh với một ít đá nhé.", "vi_guide": "IÉT, THANHKS, BEN. ↘ | Xăm LE-mần-nêid uýt-ơ BÍT-ơv AIS in-ịt. ↘"},
            {"speaker": "Emma", "text": "Have you met my friend Adele yet, Kevin?", "vi": "Cậu đã gặp bạn tớ Adele chưa, Kevin?", "vi_guide": "Hơv-iu MÉT mai FREN ơ-ĐEO iét, KÉ-vìn? ↗"},
            {"speaker": "Kevin", "text": "Yes, I've just met her. She's very friendly.", "vi": "Rồi, tớ vừa mới gặp. Cô ấy rất thân thiện.", "vi_guide": "IÉT, aiv CHỚT MÉT hơ. ↘ | Siiz VE-ri FREN-li. ↘"},
            {"speaker": "Ben", "text": "How did you spend your holiday, Adele?", "vi": "Kỳ nghỉ vừa rồi cậu đi đâu thế, Adele?", "vi_guide": "HAO đít-du SPEN do HÓ-lì-đêi, ơ-ĐEO? ↘"},
            {"speaker": "Adele", "text": "I went to South America with my best friend Kerrie.", "vi": "Tớ đi Nam Mỹ cùng bạn thân Kerrie.", "vi_guide": "Ai UEN tơ XAO-th ơ-ME-rì-kơ uýt mai BÉST FREN KE-ri. ↘"},
            {"speaker": "Emma", "text": "We're all jealous!", "vi": "Tụi tớ ghen tị quá đi!", "vi_guide": "Uia OOL GE-lợt! ↘"},
            {"speaker": "Eddie", "text": "Was it expensive?", "vi": "Chuyến đi có đắt đỏ không?", "vi_guide": "Uơz-ịt ik-SPEN-xìv? ↗"},
            {"speaker": "Adele", "text": "Not very. But I spent everything. I haven't any money left.", "vi": "Không đắt lắm. Nhưng tớ tiêu sạch hết rồi, chẳng còn đồng nào nữa.", "vi_guide": "NÓT VE-ri. ↘ | Bớt ai SPENT É-vri-thinh. ↘ | Ai HÁ-vần E-ni MÁ-ni LÉFT. ↘"}
        ]
    },
    "6": {
        "id": 6,
        "title": "Bộ Đề 06: Jasmine & Duncan (Cặp âm /e/-/ɪ/, /æ/-/ʌ/, /k/-/g/)",
        "source_papers": "Đề 10 (đã lọc trùng)",
        "part_1": [
            {"w1": "bless", "ipa1": "/bles/", "w2": "bliss", "ipa2": "/blɪs/"},
            {"w1": "leep", "ipa1": "/liːp/", "w2": "lip", "ipa2": "/lɪp/"},
            {"w1": "fan", "ipa1": "/fæn/", "w2": "fun", "ipa2": "/fʌn/"},
            {"w1": "wok", "ipa1": "/wɒk/", "w2": "walk", "ipa2": "/wɔːk/"},
            {"w1": "low", "ipa1": "/ləʊ/", "w2": "law", "ipa2": "/lɔː/"},
            {"w1": "curl", "ipa1": "/kɜːl/", "w2": "girl", "ipa2": "/ɡɜːl/"}
        ],
        "part_2": [
            {"word": "university", "pos": "n", "ipa": "/ˌjuːnəˈvɜːsəti/", "vi": "trường đại học"},
            {"word": "vegetable", "pos": "n", "ipa": "/ˈvedʒtəbəl/", "vi": "rau củ"},
            {"word": "yogurt", "pos": "n", "ipa": "/ˈjɒɡət/", "vi": "sữa chua"},
            {"word": "chairman", "pos": "n", "ipa": "/ˈtʃeəmən/", "vi": "chủ tịch hội đồng"},
            {"word": "enthusiasm", "pos": "n", "ipa": "/ɪnˈθjuːziæzəm/", "vi": "sự nhiệt tình, thích thú"},
            {"word": "explosion", "pos": "n", "ipa": "/ɪkˈspləʊʒən/", "vi": "vụ nổ"},
            {"word": "facility", "pos": "n", "ipa": "/fəˈsɪl.ə.ti/", "vi": "cơ sở vật chất"},
            {"word": "invaluable", "pos": "adj", "ipa": "/ɪnˈvæljuəbl/", "vi": "vô giá"},
            {"word": "orientation", "pos": "n", "ipa": "/ˌɔːriənˈteɪʃn/", "vi": "sự định hướng"},
            {"word": "specialty", "pos": "n", "ipa": "/ˈspeʃəlti/", "vi": "đặc sản, chuyên môn"}
        ],
        "part_3": [
            {"speaker": "Jasmine", "text": "Honey, why are you so sad? Why are you so unhappy? I don't understand.", "vi": "Anh yêu, sao anh buồn thế? Sao anh không vui vậy? Em không hiểu.", "vi_guide": "HĂ-ni, UAI a iu xâu XÁT? ↘ | UAI a iu xâu ăn-HÁ-pi? ↘ | Ai ĐÔN ăn-đơ-STÁN. ↘"},
            {"speaker": "Duncan", "text": "You don't love me, Jasmine.", "vi": "Em không yêu anh, Jasmine.", "vi_guide": "Iu ĐÔN LẮV mi, GIÁT-mìn. ↘"},
            {"speaker": "Jasmine", "text": "But Duncan, I love you very much!", "vi": "Nhưng Duncan à, em yêu anh nhiều lắm!", "vi_guide": "Bớt ĐĂN-kần, ai LẮV iu VE-ri MẮCH! ↘"},
            {"speaker": "Duncan", "text": "That's untrue, Jasmine. You love my cousin.", "vi": "Không đúng đâu, Jasmine. Em thích anh họ của anh.", "vi_guide": "Đáts ăn-TRUU, GIÁT-mìn. ↘ | Iu LẮV mai KÁ-zần. ↘"},
            {"speaker": "Jasmine", "text": "Justin?", "vi": "Justin hả?", "vi_guide": "GIÁT-stìn? ↗"},
            {"speaker": "Duncan", "text": "No, his brother.", "vi": "Không, anh trai cậu ấy cơ.", "vi_guide": "NÂU, hiz BRÁ-đơ. ↘"},
            {"speaker": "Jasmine", "text": "Dudley?", "vi": "Dudley à?", "vi_guide": "ĐẮT-li? ↗"},
            {"speaker": "Duncan", "text": "No. Stop being funny, Jasmine. Not that one. The other brother, Hunter. You think he's lovely and I'm unattractive.", "vi": "Không. Đừng đùa nữa Jasmine. Không phải người đó. Người anh kia kìa, Hunter. Em thấy anh ta đáng yêu còn anh thì kém hấp dẫn.", "vi_guide": "NÂU. ↘ | STÓP BII-inh FĂ-ni, GIÁT-mìn. ↘ | Đì Á-đơ BRÁ-đơ, HĂN-tơ. ↘ | Iu THINH hiiz LẮV-li ən aim ăn-ơ-TRÁK-tìv. ↘"}
        ]
    }
}

out_path = os.path.join(BASE_DIR, "exam_data.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(EXAM_DATA, f, ensure_ascii=False, indent=2)

print("Generated exam_data.json:")
for k, v in EXAM_DATA.items():
    print(f"  Set {k}: Part 1={len(v['part_1'])} pairs, Part 2={len(v['part_2'])} words, Part 3={len(v['part_3'])} lines")
