#!/usr/bin/env python3
"""創建測試商家資料 - 包含完整的商品資料"""

import json
from app.core.database import SessionLocal
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.core.security import get_password_hash
from geoalchemy2.elements import WKTElement

db = SessionLocal()

# 測試商家資料（含商品）- 擴充完整版
merchants_data = [
    {
        "email": "dongdamen@example.com",
        "username": "東大門夜市",
        "password": "dongda123",
        "merchant_name": "東大門國際觀光夜市",
        "description": "花蓮最大最熱鬧的夜市！占地9公頃，匯聚400多個攤位，是東台灣最具規模的觀光夜市。分為福町夜市、原住民一條街、各省一條街、大陸各省一條街四大區域，每區都有獨特魅力。這裡不只有道地的花蓮小吃，還有來自全台各地的經典美食，更有原住民特色料理，讓您一次吃遍台灣味！夜市營業至深夜，是體驗花蓮夜生活、品嚐在地美食的最佳去處。",
        "category": "食",
        "phone": "03-8322111",
        "address": "花蓮縣花蓮市中山路50號",
        "latitude": 23.9871,
        "longitude": 121.6015,
        "business_hours": "週一至週日 17:00-00:00",
        "logo_url": "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=400",
        "cover_image_url": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1200",
        "products": [
            {
                "name": "原住民烤山豬肉",
                "description": "使用花蓮在地山豬肉，以傳統原住民烤肉方式烹調，肉質鮮嫩多汁，帶有炭火香氣。搭配特製香料，口感獨特。每份含5串，適合3-4人分享。山豬肉經過特殊醃製，保留肉質原始風味，是夜市最具特色的原住民美食代表。",
                "category": "原住民美食",
                "price": 250.0,
                "original_price": 280.0,
                "stock": 50,
                "images": json.dumps(["https://images.unsplash.com/photo-1529193591184-b1d58069ecdd?w=500"]),
                "specifications": json.dumps({"份量": "5串/份", "辣度": "小辣", "保存方式": "現做現吃", "熱量": "約450卡"}),
                "is_featured": True,
            },
            {
                "name": "炸彈蔥油餅",
                "description": "東大門夜市超人氣排隊小吃！使用宜蘭三星蔥製作，外皮酥脆、內餡鬆軟，中間夾入半熟蛋，一咬下去蛋汁四溢，蔥香撲鼻。每日現做限量供應，晚來就吃不到了！餅皮層層疊疊，口感豐富，是夜市必吃美食NO.1！",
                "category": "小吃",
                "price": 60.0,
                "stock": 100,
                "images": json.dumps(["https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=500"]),
                "specifications": json.dumps({"尺寸": "直徑15cm", "口味": "原味/辣味可選", "熱量": "約350卡", "等候時間": "約5-10分鐘"}),
                "is_featured": True,
            },
            {
                "name": "花枝燒",
                "description": "新鮮花枝漿手工製作，加入整尾花枝腳，口感Q彈有嚼勁。外層刷上特製醬料，香氣十足。使用當日新鮮海鮮，絕不使用冷凍品。是夜市最經典的排隊美食之一，每天銷售超過500支！",
                "category": "海鮮",
                "price": 80.0,
                "stock": 80,
                "images": json.dumps(["https://images.unsplash.com/photo-1580959375944-57267ae0a398?w=500"]),
                "specifications": json.dumps({"重量": "約200g", "配料": "花枝漿+花枝腳", "醬料": "甜辣/原味", "產地": "花蓮近海"}),
            },
            {
                "name": "小米酒套餐（3瓶）",
                "description": "原住民傳統釀製小米酒，使用花蓮在地小米，經過發酵熟成，酒精濃度適中，帶有淡淡米香和甘甜口感。套餐含3瓶，精美包裝，適合送禮。通過SGS檢驗合格，品質保證。喝小米酒配烤肉，體驗最道地的原住民文化！",
                "category": "飲品",
                "price": 450.0,
                "original_price": 500.0,
                "stock": 30,
                "images": json.dumps(["https://images.unsplash.com/photo-1510591509098-f4fdc6d0ff04?w=500"]),
                "specifications": json.dumps({"容量": "300ml x 3瓶", "酒精度": "12%", "保存期限": "1年", "認證": "SGS檢驗合格", "警語": "未成年請勿飲酒"}),
            },
            {
                "name": "臭豆腐套餐",
                "description": "台灣經典小吃，使用傳統發酵方式製作的臭豆腐，外酥內嫩，搭配特製泡菜和醬料。套餐含5塊臭豆腐、泡菜、小黃瓜。可選清蒸或油炸，各有風味。豆腐本身使用非基改黃豆製作，健康美味。",
                "category": "小吃",
                "price": 70.0,
                "stock": 60,
                "images": json.dumps(["https://images.unsplash.com/photo-1626776876729-bab4fe8c1ef2?w=500"]),
                "specifications": json.dumps({"份量": "5塊", "配料": "泡菜+小黃瓜", "口味": "清蒸/油炸", "豆腐": "非基改黃豆"}),
            },
            {
                "name": "馬告香腸",
                "description": "原住民特色香腸，使用高山馬告（山胡椒）調味，帶有獨特的檸檬香氣。純手工灌製，肉質飽滿，風味獨特。選用台灣本土豬肉，無添加防腐劑。馬告是珍貴的原住民香料，具有獨特的香氣和風味。",
                "category": "原住民美食",
                "price": 100.0,
                "stock": 40,
                "images": json.dumps(["https://images.unsplash.com/photo-1612927601601-6638404737ce?w=500"]),
                "specifications": json.dumps({"重量": "4條/份", "特色": "含馬告香料", "保存": "冷藏5天", "豬肉": "台灣本土豬"}),
                "is_featured": True,
            },
            {
                "name": "烤魷魚",
                "description": "特大魷魚以炭火燒烤，肉質Q彈鮮美。刷上特製蒜蓉醬汁，香氣四溢。使用整隻魷魚，份量十足。魷魚來自宜蘭南方澳，品質新鮮保證。是夜市經典的海鮮燒烤選擇。",
                "category": "海鮮",
                "price": 150.0,
                "stock": 35,
                "images": json.dumps(["https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=500"]),
                "specifications": json.dumps({"重量": "約300g", "產地": "宜蘭南方澳", "醬料": "蒜蓉/原味", "烹調": "炭火燒烤"}),
            },
            {
                "name": "章魚燒（8顆）",
                "description": "日式章魚燒，使用整塊章魚肉，外層酥脆內層軟嫩。淋上特製醬汁、美奶滋、柴魚片、海苔粉。現點現做，熱騰騰上桌。麵糊配方獨特，口感滑順。",
                "category": "日式料理",
                "price": 80.0,
                "stock": 70,
                "images": json.dumps(["https://images.unsplash.com/photo-1606899555535-db05c3627f39?w=500"]),
                "specifications": json.dumps({"數量": "8顆", "餡料": "章魚+高麗菜", "醬料": "章魚燒醬+美奶滋", "等候時間": "8-10分鐘"}),
            },
            {
                "name": "烤玉米",
                "description": "使用花蓮瑞穗鄉的甜玉米，炭火慢烤至表皮微焦。刷上奶油醬汁，撒上特調香料粉。玉米粒飽滿香甜，帶有炭烤香氣。可選原味或辣味。夏季限定使用當季最新鮮的水果玉米！",
                "category": "小吃",
                "price": 50.0,
                "stock": 90,
                "images": json.dumps(["https://images.unsplash.com/photo-1551754655-cd27e38d2076?w=500"]),
                "specifications": json.dumps({"產地": "花蓮瑞穗", "重量": "約250g", "口味": "原味/辣味", "季節": "夏季水果玉米"}),
            },
            {
                "name": "大腸包小腸",
                "description": "台灣夜市經典小吃！特大糯米腸包裹台式香腸，配上酸菜、小黃瓜、蒜頭、香菜等配料。糯米腸Q彈有嚼勁，香腸鮮嫩多汁。一口咬下層次豐富，是夜市必吃美食。",
                "category": "小吃",
                "price": 65.0,
                "stock": 75,
                "images": json.dumps(["https://images.unsplash.com/photo-1612838734787-1becfff75e33?w=500"]),
                "specifications": json.dumps({"份量": "1份", "配料": "酸菜+小黃瓜+蒜頭+香菜", "糯米腸": "手工製作", "辣度": "可調整"}),
            },
            {
                "name": "炸雞排（特大）",
                "description": "比臉還大的超大雞排！使用嚴選雞胸肉，裹上獨家調配的麵衣，炸至金黃酥脆。外酥內嫩，肉汁豐富。可選五香、香辣、椒鹽等多種口味。每日限量供應，晚來就賣完啦！",
                "category": "小吃",
                "price": 85.0,
                "stock": 60,
                "images": json.dumps(["https://images.unsplash.com/photo-1562967914-608f82629710?w=500"]),
                "specifications": json.dumps({"重量": "約350g", "口味": "五香/香辣/椒鹽", "特色": "比臉大", "雞肉": "台灣土雞"}),
                "is_featured": True,
            },
            {
                "name": "珍珠奶茶（大杯）",
                "description": "經典台灣珍珠奶茶，使用高品質茶葉，搭配香濃鮮奶和Q彈珍珠。珍珠每日手工現煮，口感最佳。可調整甜度和冰度。夏日消暑、冬日暖心的最佳飲品！",
                "category": "飲品",
                "price": 55.0,
                "stock": 120,
                "images": json.dumps(["https://images.unsplash.com/photo-1525385133512-2f3bdd039054?w=500"]),
                "specifications": json.dumps({"容量": "700ml", "甜度": "可調整", "冰度": "可調整", "珍珠": "手工現煮"}),
            },
        ],
    },
    {
        "email": "silksplace@example.com",
        "username": "太魯閣晶英酒店",
        "password": "taroko123",
        "merchant_name": "太魯閣晶英酒店",
        "description": "太魯閣國家公園內唯一的國際級五星度假酒店，享譽國際的頂級住宿體驗。坐落於天祥，四周環繞壯麗山景，推窗即見太魯閣峽谷絕景。酒店設計融合現代奢華與原住民文化，提供160間精緻客房，每間都配備景觀陽台。設施完善：天然溫泉SPA、無邊際泳池、健身中心、兒童遊戲室、精緻餐廳。提供中西日式料理、下午茶、客房服務。專業禮賓團隊可安排太魯閣導覽、泛舟、溯溪等活動。曾獲TripAdvisor卓越獎，是探索太魯閣的最佳住宿選擇。",
        "category": "住",
        "phone": "03-8691155",
        "address": "花蓮縣秀林鄉天祥路18號",
        "latitude": 24.1947,
        "longitude": 121.4892,
        "business_hours": "24小時營業",
        "logo_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=400",
        "cover_image_url": "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=1200",
        "products": [
            {
                "name": "豪華山景雙人房（一晚）",
                "description": "45平方米寬敞客房，配備King Size特大雙人床、獨立景觀陽台，可180度眺望太魯閣峽谷與立霧溪美景。房內設施：免費高速WiFi、55吋4K智慧電視、Nespresso膠囊咖啡機、迷你吧、保險箱、浴袍拖鞋。浴室配備獨立浴缸和淋浴間、BVLGARI盥洗用品。含豐盛自助早餐、免費使用天然溫泉設施、健身房、泳池。24小時客房服務。",
                "category": "客房",
                "price": 8800.0,
                "original_price": 10000.0,
                "stock": 15,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=500",
                    "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "豪華雙人房",
                    "坪數": "45平方米",
                    "床型": "King Size床",
                    "可住人數": "2大人+1小孩（12歲以下）",
                    "含早餐": "雙人自助早餐",
                    "入住時間": "15:00後",
                    "退房時間": "中午12:00",
                    "景觀": "太魯閣峽谷山景"
                }),
                "is_featured": True,
            },
            {
                "name": "尊榮套房（一晚）",
                "description": "80平方米頂級套房，獨立客廳與臥室空間，180度環景落地窗，將太魯閣絕美景色盡收眼底。客廳配備L型沙發、65吋電視、書桌、茶几。臥室配備King Size床、獨立更衣室。浴室設有私人溫泉池、蒸氣浴、按摩浴缸、雙洗手台。提供專屬管家服務、迎賓水果拼盤、免費迷你吧飲料、晚間Turn Down服務。含雙人早餐、下午茶、Happy Hour。",
                "category": "客房",
                "price": 16800.0,
                "original_price": 18800.0,
                "stock": 5,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1590490360182-c33d57733427?w=500",
                    "https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "尊榮套房",
                    "坪數": "80平方米",
                    "床型": "King Size床",
                    "可住人數": "2大人+2小孩",
                    "特色": "私人溫泉池+專屬管家",
                    "含早餐": "是",
                    "附加服務": "下午茶+Happy Hour",
                    "景觀": "180度環景"
                }),
                "is_featured": True,
            },
            {
                "name": "家庭四人房（一晚）",
                "description": "60平方米家庭友善房型，配備兩張Queen Size雙人床，適合親子家庭。房內提供兒童帳篷、玩具、繪本、兒童浴袍拖鞋。浴室配備兒童專用洗沐用品、奶瓶消毒鍋、澡盆。含四人自助早餐、兒童遊戲室免費使用、兒童泳池。可免費加床（12歲以下兒童）。",
                "category": "客房",
                "price": 12000.0,
                "stock": 8,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1598928506311-c55ded91a20c?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "家庭四人房",
                    "坪數": "60平方米",
                    "床型": "2張Queen Size床",
                    "可住人數": "4人（可加床）",
                    "含早餐": "四人份",
                    "兒童友善": "提供兒童備品",
                    "特色": "兒童遊戲室+兒童泳池"
                }),
            },
            {
                "name": "雙人下午茶套餐",
                "description": "五星主廚精心製作的英式三層下午茶，呈現在景觀餐廳「梅園」，邊品茗邊欣賞峽谷美景。上層：6款精緻法式甜點（馬卡龍、水果塔、巧克力蛋糕等）。中層：4款英式司康配果醬與凝脂奶油。下層：4款鹹點（三明治、鹹派、沙拉）。搭配精選茶品（大吉嶺、伯爵茶、花草茶）或現磨咖啡（美式、卡布奇諾、拿鐵）無限續杯。使用花蓮在地食材，融合太魯閣原住民元素。",
                "category": "餐飲",
                "price": 1280.0,
                "original_price": 1480.0,
                "stock": 25,
                "images": json.dumps(["https://images.unsplash.com/photo-1594631252845-29fc4cc8cde9?w=500"]),
                "specifications": json.dumps({
                    "人數": "2人份",
                    "用餐時間": "14:30-17:00",
                    "內容": "三層點心塔+飲品無限續杯",
                    "用餐地點": "梅園景觀餐廳",
                    "需預約": "建議提前1天預約",
                    "供應時間": "每日下午"
                }),
                "is_featured": True,
            },
            {
                "name": "中式套餐（雙人）",
                "description": "行政主廚特製中式料理套餐，精選在地食材烹調。套餐內容：前菜拼盤、季節時蔬、海鮮料理（清蒸鮮魚或干貝）、肉類主菜（紅燒牛腱或宮保雞丁）、炒飯或麵食、季節水果、甜點。可搭配中式茶品或台灣精釀啤酒。適合不喜歡西餐的客人，或想品嚐中式料理精髓。",
                "category": "餐飲",
                "price": 2200.0,
                "stock": 15,
                "images": json.dumps(["https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=500"]),
                "specifications": json.dumps({
                    "人數": "2人份",
                    "菜色": "前菜+主菜+湯品+甜點",
                    "用餐地點": "天祥中餐廳",
                    "用餐時間": "11:30-14:00、17:30-21:00",
                    "需預約": "是"
                }),
            },
            {
                "name": "日式會席料理（單人）",
                "description": "日籍料理長親自監製的會席料理，呈現日本料理的精緻與藝術。包含：先付（前菜）、造里（生魚片拼盤）、煮物（季節燉煮）、燒物（烤魚或和牛）、揚物（天婦羅）、食事（壽司或烏龍麵）、甘味（甜點）。食材每日新鮮空運，保證品質。適合喜愛日本料理的饕客。",
                "category": "餐飲",
                "price": 2800.0,
                "stock": 10,
                "images": json.dumps(["https://images.unsplash.com/photo-1580822184713-fc5400e7fe10?w=500"]),
                "specifications": json.dumps({
                    "人數": "1人份",
                    "料理": "日式會席7道式",
                    "用餐地點": "天祥日本料理",
                    "用餐時間": "17:30-21:00",
                    "特色": "日籍料理長監製",
                    "需預約": "提前1天預約"
                }),
            },
            {
                "name": "SPA精油按摩（90分鐘）",
                "description": "峇里島專業芳療師提供的頂級全身精油按摩，使用ESPA有機精油。療程包含：足浴（10分）、全身去角質（20分）、精油按摩（60分）- 含肩頸、背部、腿部、手臂深層按摩，舒緩旅途疲勞、促進血液循環。療程前提供花草茶、療程後30分鐘放鬆休息時間。獨立VIP包廂，環境優雅寧靜，搭配輕音樂和香氛。",
                "category": "SPA",
                "price": 3200.0,
                "original_price": 3600.0,
                "stock": 10,
                "images": json.dumps(["https://images.unsplash.com/photo-1544161515-4ab6ce6db874?w=500"]),
                "specifications": json.dumps({
                    "時長": "90分鐘",
                    "服務內容": "足浴+去角質+全身按摩",
                    "精油": "ESPA有機精油",
                    "芳療師": "峇里島專業認證",
                    "需預約": "建議提前2天預約",
                    "營業時間": "10:00-22:00"
                }),
            },
            {
                "name": "情侶SPA套餐（120分鐘）",
                "description": "專為情侶設計的雙人SPA體驗，在獨立雙人包廂同時進行。包含：雙人足浴、身體去角質、熱石按摩、臉部保養、頭部按摩。使用玫瑰精油，營造浪漫氛圍。療程中提供香檳或果汁、巧克力。療程後享用下午茶點心。完美的紀念日或求婚場所。可事先安排玫瑰花瓣布置、燭光、客製化服務。",
                "category": "SPA",
                "price": 8800.0,
                "stock": 4,
                "images": json.dumps(["https://images.unsplash.com/photo-1596178060671-7a80dc8059ea?w=500"]),
                "specifications": json.dumps({
                    "時長": "120分鐘",
                    "人數": "2人",
                    "服務": "雙人同時進行",
                    "包廂": "獨立雙人包廂",
                    "附贈": "香檳+下午茶",
                    "可加購": "玫瑰花瓣布置",
                    "需預約": "提前3天預約"
                }),
                "is_featured": True,
            },
            {
                "name": "太魯閣深度導覽一日遊",
                "description": "專業導遊帶領深度探索太魯閣國家公園UNESCO世界遺產級景點！造訪：燕子口步道、九曲洞、長春祠、白楊步道、水簾洞。提供專車接送、專業生態與地質講解、安全帽、礦泉水、在地風味午餐（原住民料理或太魯閣特色餐）。小團制最多12人，品質保證。導遊擁有國家公園解說證，講解深入淺出，適合各年齡層。贈送太魯閣紀念品。",
                "category": "體驗活動",
                "price": 2200.0,
                "original_price": 2500.0,
                "stock": 20,
                "images": json.dumps(["https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?w=500"]),
                "specifications": json.dumps({
                    "時長": "8小時（09:00-17:00）",
                    "含午餐": "原住民風味餐",
                    "交通": "專車接送",
                    "人數限制": "最多12人/團",
                    "導遊": "國家公園認證解說員",
                    "提供": "安全帽+礦泉水+保險",
                    "贈品": "太魯閣紀念品"
                }),
            },
            {
                "name": "立霧溪泛舟體驗（半日）",
                "description": "刺激的立霧溪泛舟冒險！由專業教練帶領，在太魯閣峽谷激流中乘風破浪。全程約3小時，含行前安全教學、裝備穿戴、泛舟體驗、沖洗更衣。提供全套裝備：橡皮艇、救生衣、安全帽、防水袋。教練持有救生員證照，安全有保障。途中可欣賞峽谷美景、體驗激流快感。適合喜愛冒險、體力良好者。含午餐便當、飲料、保險。",
                "category": "體驗活動",
                "price": 1800.0,
                "stock": 16,
                "images": json.dumps(["https://images.unsplash.com/photo-1501594907352-04cda38ebc29?w=500"]),
                "specifications": json.dumps({
                    "時長": "半日（4小時含接送）",
                    "泛舟時間": "約3小時",
                    "含裝備": "橡皮艇+救生衣+安全帽+防水袋",
                    "教練": "持證教練1對6",
                    "年齡限制": "12-65歲",
                    "體重限制": "40-100公斤",
                    "季節": "4-10月",
                    "含餐": "午餐便當"
                }),
            },
            {
                "name": "溯溪探險半日遊",
                "description": "清涼刺激的溯溪體驗！在專業教練帶領下，溯溪而上探索太魯閣秘境瀑布。穿著防寒衣在溪流中跳水、攀岩、泳渡、滑瀑，充滿挑戰與樂趣。全程3小時，含教學、溯溪、午餐。提供全套裝備：防寒衣、救生衣、安全帽、溯溪鞋、防水袋。教練具專業證照，每6人配1位教練。含行前簡報、熱薑茶、便當、接送、保險。夏日消暑首選！",
                "category": "體驗活動",
                "price": 1600.0,
                "stock": 18,
                "images": json.dumps(["https://images.unsplash.com/photo-1518281361980-b26bfd556770?w=500"]),
                "specifications": json.dumps({
                    "時長": "半日（4小時含接送）",
                    "溯溪時間": "約3小時",
                    "含裝備": "防寒衣+救生衣+安全帽+溯溪鞋",
                    "教練": "專業溯溪教練1對6",
                    "年齡限制": "10-60歲",
                    "季節": "5-9月",
                    "含餐": "熱薑茶+便當",
                    "難度": "初中級"
                }),
            },
        ],
    },

    {
        "email": "qixingtan@example.com",
        "username": "七星潭海景民宿",
        "password": "qixing123",
        "merchant_name": "七星潭海景民宿",
        "description": "坐擁太平洋第一排無敵海景的溫馨民宿，距離七星潭海灘僅步行3分鐘！每間房都配有大片落地窗或景觀陽台，清晨在房內即可欣賞日出，夜晚聆聽海浪聲入眠。民宿由在地家族用心經營，主人Jake曾任職五星飯店，退休後返鄉打造這座夢想民宿。提供豐富的旅遊資訊、私房景點推薦、免費自行車租借。早餐使用花蓮在地食材手工製作，有機無毒，讓您品嚐最道地的花蓮味。公共空間寬敞舒適，設有閱讀區、觀海露台、烤肉區。適合家庭出遊、情侶度假、朋友聚會。可協助預訂海上活動、包車服務。",
        "category": "住",
        "phone": "03-8221234",
        "address": "花蓮縣新城鄉海岸路1號",
        "latitude": 24.0342,
        "longitude": 121.6229,
        "business_hours": "24小時接待（需提前告知抵達時間）",
        "logo_url": "https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=400",
        "cover_image_url": "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=1200",
        "products": [
            {
                "name": "海景雙人套房（一晚）",
                "description": "12坪寬敞雙人房，180度大片落地窗面向太平洋，七星潭海景第一排！清晨可在房內躺著欣賞日出，夜晚觀星、聽海浪。房內配備Queen Size舒適雙人床（獨立筒床墊）、50吋智慧電視、Netflix、冷暖空調、除濕機、冰箱、快煮壺、吹風機、保險箱。浴室乾濕分離、免治馬桶、盥洗備品（使用環保補充包）。含主人手作早餐（中西式可選）、免費停車、自行車租借、旅遊諮詢。步行3分鐘到七星潭海灘，5分鐘到四八高地戰備坑道。",
                "category": "客房",
                "price": 2800.0,
                "original_price": 3200.0,
                "stock": 6,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=500",
                    "https://images.unsplash.com/photo-1584132967334-10e028bd69f7?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "海景雙人房",
                    "坪數": "12坪（約40平方米）",
                    "床型": "Queen Size床（160x200cm）",
                    "可住人數": "2人（不可加床）",
                    "含早餐": "手作中西式早餐",
                    "特色": "太平洋第一排海景",
                    "入住時間": "15:00後（可提前寄放行李）",
                    "退房時間": "11:00前（可延後寄放行李）",
                    "景觀": "180度海景"
                }),
                "is_featured": True,
            },
            {
                "name": "家庭四人房（一晚）",
                "description": "18坪超大家庭房，兩張Queen Size雙人床，適合家庭或朋友出遊。獨立陽台可直接欣賞海景，夜晚聆聽海浪聲入眠。房內提供兒童備品：兒童牙刷、拖鞋、浴巾、奶瓶消毒鍋、澡盆、兒童馬桶座、童書繪本。另有嬰兒床、兒童餐椅可免費借用。含豐盛四人早餐、免費停車（含代客停車）、自行車（可借親子車或兒童車）。鄰近七星潭海灘、曼波海灘，適合親子戲水、騎自行車。",
                "category": "客房",
                "price": 4200.0,
                "original_price": 4800.0,
                "stock": 4,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1598928506311-c55ded91a20c?w=500",
                    "https://images.unsplash.com/photo-1560185893-a55cbc8c57e8?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "家庭四人房",
                    "坪數": "18坪（約60平方米）",
                    "床型": "2張Queen Size床",
                    "可住人數": "4人（可加床）",
                    "含早餐": "四人份",
                    "兒童友善": "提供完整兒童備品",
                    "特色": "獨立陽台+海景",
                    "可借用": "嬰兒床+兒童餐椅"
                }),
            },
            {
                "name": "蜜月海景套房（一晚）",
                "description": "15坪浪漫蜜月套房，King Size大床，180度環景海景落地窗，獨立景觀浴缸（可邊泡澡邊看海）。房間布置溫馨浪漫，提供迎賓水果、氣泡酒、巧克力。浴室配備雙洗手台、淋浴與浴缸分離。含雙人豪華早餐（早餐可選房內享用）、免費停車。可事先預約特殊布置：玫瑰花瓣、蠟燭、氣球、求婚字卡等（另計費）。最適合蜜月、紀念日、求婚。晚上可在陽台觀星、看海，超級浪漫！",
                "category": "客房",
                "price": 5200.0,
                "stock": 2,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=500",
                    "https://images.unsplash.com/photo-1618773928121-c32242e63f39?w=500"
                ]),
                "specifications": json.dumps({
                    "房型": "蜜月套房",
                    "坪數": "15坪",
                    "床型": "King Size床（180x200cm）",
                    "可住人數": "2人",
                    "含早餐": "豪華雙人早餐",
                    "特色": "景觀浴缸+環景海景",
                    "附贈": "迎賓水果+氣泡酒+巧克力",
                    "可加購": "浪漫布置服務",
                    "適合": "蜜月/紀念日/求婚"
                }),
                "is_featured": True,
            },
            {
                "name": "電動自行車租借（全天）",
                "description": "提供高品質GIANT電動輔助自行車，輕鬆騎乘遊覽七星潭海岸線與花蓮市區！電池續航力可達60公里，適合前往周邊景點：四八高地、曼波海灘、花蓮市區、松園別館、慶修院。提供安全帽、車鎖、簡易工具、行動電源、防水袋、詳細景點地圖、推薦路線。出發前會教學基本操作。若中途有問題可隨時電話聯絡，老闆會開車去救援！",
                "category": "租借服務",
                "price": 500.0,
                "stock": 12,
                "images": json.dumps(["https://images.unsplash.com/photo-1571333250630-f0230c320b6d?w=500"]),
                "specifications": json.dumps({
                    "租借時間": "全天（08:00-18:00，10小時）",
                    "車款": "GIANT電動輔助自行車",
                    "續航力": "約60公里",
                    "提供": "安全帽+地圖+工具+行動電源",
                    "押金": "需押身分證或3000元",
                    "保險": "含第三責任險",
                    "適合": "輕鬆遊覽花蓮"
                }),
            },
            {
                "name": "一般自行車租借（全天）",
                "description": "提供淑女車、登山車，適合短程騎乘或在七星潭周邊慢遊。車況良好，定期保養。提供安全帽、車鎖、前車籃。可騎到七星潭海灘、漁港、四八高地。適合悠閒騎乘、拍照、欣賞海景。老闆會推薦私房拍照點！",
                "category": "租借服務",
                "price": 200.0,
                "stock": 15,
                "images": json.dumps(["https://images.unsplash.com/photo-1519583272095-6433daf26b6e?w=500"]),
                "specifications": json.dumps({
                    "租借時間": "全天（08:00-18:00）",
                    "車款": "淑女車/登山車",
                    "提供": "安全帽+車鎖+車籃",
                    "押金": "需押身分證或1000元",
                    "適合": "短程騎乘"
                }),
            },
            {
                "name": "親子自行車租借（半天）",
                "description": "專為親子設計的自行車租借！提供親子車（後座可載小孩）、兒童自行車（12吋-20吋）、兒童安全帽。後座配有兒童安全座椅和安全帶。適合親子共遊七星潭、拍全家福照片。老闆會推薦適合親子的安全路線。",
                "category": "租借服務",
                "price": 300.0,
                "stock": 8,
                "images": json.dumps(["https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500"]),
                "specifications": json.dumps({
                    "租借時間": "半天（4小時）",
                    "車款": "親子車+兒童車",
                    "提供": "兒童安全座椅+兒童安全帽",
                    "年齡": "3-12歲兒童適用",
                    "押金": "需押身分證"
                }),
            },
            {
                "name": "SUP立槳體驗課程（2小時）",
                "description": "在七星潭清澈海域體驗最夯的SUP立槳運動！專業教練帶領，從基礎教學到海上實操，完全不會也能快速上手。提供全套裝備：SUP板、槳、救生衣、防水袋、防寒衣（冬季）。教練持有救生員證照、SUP教練證，安全有保障。可拍攝海上美照、體驗在海上行走的快感。適合初學者、情侶、朋友團體。依海況彈性調整時間，安全第一。含簡易盥洗、熱薑茶、保險。",
                "category": "水上活動",
                "price": 1200.0,
                "original_price": 1500.0,
                "stock": 16,
                "images": json.dumps(["https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=500"]),
                "specifications": json.dumps({
                    "時長": "2小時（含教學40分+實操80分）",
                    "難度": "初學者適合",
                    "含裝備": "SUP板+槳+救生衣+防水袋+防寒衣",
                    "教練": "持證教練1對6（最多6人）",
                    "年齡限制": "10-65歲",
                    "會游泳": "不需要（有救生衣）",
                    "季節": "4-10月（依海況）",
                    "附贈": "熱薑茶+照片"
                }),
                "is_featured": True,
            },
            {
                "name": "獨木舟體驗課程（2小時）",
                "description": "划著獨木舟在七星潭海上冒險！比SUP更穩定，更適合親子或不諳水性的朋友。專業教練教學，從基礎划槳技巧到海上巡航。可以划到近海看魚、欣賞海岸線、享受在海上的寧靜。提供雙人獨木舟、槳、救生衣、防水袋。教練比例1對4，安全有保障。適合情侶、親子、初學者。含簡易盥洗、熱飲、保險。",
                "category": "水上活動",
                "price": 1000.0,
                "stock": 12,
                "images": json.dumps(["https://images.unsplash.com/photo-1502933691298-84fc14542831?w=500"]),
                "specifications": json.dumps({
                    "時長": "2小時",
                    "難度": "簡單（比SUP穩）",
                    "艇型": "雙人獨木舟",
                    "含裝備": "獨木舟+槳+救生衣+防水袋",
                    "教練": "1對4",
                    "年齡限制": "8-70歲",
                    "適合": "親子/情侶/初學者",
                    "季節": "全年（依海況）"
                }),
            },
            {
                "name": "星空電影院包場（2小時）",
                "description": "民宿獨家特色服務！在面海露台設置投影設備，邊欣賞星空海景邊看電影，超級浪漫！提供舒適懶骨頭沙發、毛毯、抱枕、爆米花、飲料、零食。可自選電影或使用Netflix、Disney+。最適合情侶約會、朋友聚會、家庭包場。白天看海聽浪、夜晚觀星看電影，完美的花蓮慢活體驗。可搭配烤肉（另計費）。需提前2天預約。",
                "category": "體驗活動",
                "price": 1800.0,
                "stock": 2,
                "images": json.dumps(["https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500"]),
                "specifications": json.dumps({
                    "時長": "2小時",
                    "人數": "2-6人",
                    "提供": "投影設備+音響+座椅+點心+飲料",
                    "影片": "自選或Netflix/Disney+",
                    "時段": "19:00-21:00或21:00-23:00",
                    "場地": "面海露台（有遮雨棚）",
                    "需預約": "提前2天",
                    "可加購": "烤肉+啤酒"
                }),
                "is_featured": True,
            },
            {
                "name": "包車一日遊服務",
                "description": "民宿老闆親自開車帶您深度遊花蓮！不用人擠人、不用趕時間，專屬私人導遊。可客製化行程，推薦路線：太魯閣+清水斷崖、縱谷線（雲山水+鯉魚潭+瑞穗牧場）、海線（七星潭+石梯坪+磯崎）。老闆是花蓮在地人，會帶您去私房景點、推薦在地美食。車輛為7人座休旅車，舒適寬敞。含油資、過路費、礦泉水、旅遊諮詢。午餐、門票、體驗活動另計。",
                "category": "包車服務",
                "price": 3500.0,
                "stock": 2,
                "images": json.dumps(["https://images.unsplash.com/photo-1449965408869-eaa3f722e40d?w=500"]),
                "specifications": json.dumps({
                    "時長": "8小時（09:00-17:00）",
                    "車型": "7人座休旅車",
                    "司機": "民宿老闆親自開車",
                    "人數": "1-6人",
                    "含": "油資+過路費+礦泉水",
                    "不含": "午餐+門票+活動費",
                    "路線": "可客製化",
                    "需預約": "提前3天"
                }),
            },
        ],
    },
    {
        "email": "zengji@example.com",
        "username": "曾記麻糬",
        "password": "zengji123",
        "merchant_name": "曾記麻糬總店",
        "description": "創立於1970年的花蓮麻糬老字號，傳承三代的手工好味道！堅持使用花蓮在地優質糯米、純天然內餡，每日新鮮現做，不添加任何防腐劑。招牌商品包括花生麻糬、芝麻麻糬、紅豆麻糬、抹茶麻糬等，是花蓮最佳伴手禮選擇。曾記麻糬深受在地人和遊客喜愛，多次獲得花蓮十大伴手禮、遊客最愛伴手禮等殊榮。除了經典麻糬，還有創新的麻糬冰淇淋、花蓮薯等特色商品。門市設有試吃區，歡迎品嚐比較。提供精美禮盒包裝，適合送禮。另提供真空包裝，方便攜帶和保存。全台灣唯一使用花蓮在地糯米的麻糬品牌，品質掛保證！",
        "category": "食",
        "phone": "03-8351029",
        "address": "花蓮縣花蓮市中華路65號",
        "latitude": 23.9765,
        "longitude": 121.6044,
        "business_hours": "週一至週日 08:00-22:00（全年無休）",
        "logo_url": "https://images.unsplash.com/photo-1581873372796-a28bbb6d6eb0?w=400",
        "cover_image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=1200",
        "products": [
            {
                "name": "花生麻糬（6入盒裝）",
                "description": "曾記麻糬的招牌商品，銷售冠軍！使用花蓮富里鄉特選一等糯米，經72小時浸泡、蒸煮、搗製而成。內餡為香濃花生粉，選用台灣本土花生，研磨成細緻花生粉，搭配適量二砂糖。外皮Q彈軟糯、內餡甜而不膩，入口即化。每日清晨5點開始製作，保證新鮮。保存期限7天（常溫），建議3天內食用最佳。是花蓮伴手禮必買NO.1，每年銷售超過100萬盒！",
                "category": "麻糬",
                "price": 120.0,
                "stock": 300,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=500",
                    "https://images.unsplash.com/photo-1586190848861-99aa4a171e90?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "6入/盒",
                    "口味": "花生",
                    "保存期限": "7天（常溫）、14天（冷藏）",
                    "重量": "約330g",
                    "成分": "花蓮糯米+台灣花生+二砂糖",
                    "無添加": "無防腐劑、無色素、無香料",
                    "熱量": "約80卡/顆",
                    "獲獎": "花蓮十大伴手禮"
                }),
                "is_featured": True,
            },
            {
                "name": "綜合麻糬禮盒（12入）",
                "description": "最受歡迎的綜合禮盒！精選四種人氣口味完美組合：香濃花生、養生黑芝麻、經典紅豆、清新抹茶，各3入。精美雙層禮盒包裝，搭配提袋，送禮體面大方。每顆麻糬都是當日手工現做，口感新鮮Q彈。內附產品介紹卡、食用說明。適合送給長輩、朋友、同事，是商務送禮、節慶送禮的最佳選擇。可客製化禮盒內容搭配。",
                "category": "麻糬",
                "price": 280.0,
                "original_price": 320.0,
                "stock": 200,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "12入/盒（花生3+芝麻3+紅豆3+抹茶3）",
                    "包裝": "精美雙層禮盒+專屬提袋",
                    "保存期限": "7天（常溫）",
                    "適合": "送禮首選",
                    "附贈": "產品介紹卡",
                    "可客製": "禮盒內容可調整"
                }),
                "is_featured": True,
            },
            {
                "name": "黑芝麻麻糬（6入盒裝）",
                "description": "養生保健首選！嚴選台灣雲林黑芝麻，低溫烘焙後細磨成粉，保留完整營養與香氣。黑芝麻富含鈣質、鐵質、維生素E，是養生保健的好選擇。外皮軟Q，內餡綿密，芝麻香氣濃郁、甜度適中。特別受到長輩喜愛，是孝敬父母的好禮。黑芝麻含油脂較高，冷藏後食用風味更佳。",
                "category": "麻糬",
                "price": 130.0,
                "stock": 250,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1567620832903-9fc6debc209f?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "6入/盒",
                    "口味": "黑芝麻",
                    "保存期限": "7天（常溫）",
                    "重量": "約330g",
                    "成分": "花蓮糯米+台灣黑芝麻+二砂糖",
                    "特色": "養生健康、富含鈣鐵",
                    "建議": "冷藏後更美味",
                    "熱量": "約85卡/顆"
                }),
            },
            {
                "name": "紅豆麻糬（6入盒裝）",
                "description": "經典懷舊好滋味！使用屏東萬丹紅豆，經長時間熬煮成綿密紅豆泥內餡，保留部分紅豆顆粒口感。紅豆富含纖維質和鐵質，是健康的甜點選擇。紅豆泥甜而不膩，搭配Q軟的麻糬皮，層次豐富、口感絕佳。冷藏後食用，紅豆餡更加綿密，風味更佳。深受女性朋友喜愛！",
                "category": "麻糬",
                "price": 120.0,
                "stock": 220,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "6入/盒",
                    "口味": "紅豆",
                    "保存期限": "7天（常溫）、14天（冷藏）",
                    "成分": "花蓮糯米+萬丹紅豆+二砂糖",
                    "特色": "富含纖維質和鐵質",
                    "建議": "冷藏後更好吃",
                    "熱量": "約75卡/顆"
                }),
            },
            {
                "name": "抹茶麻糬（6入盒裝）",
                "description": "日式清新風味！使用日本宇治抹茶粉製作，抹茶香氣清新雅緻、色澤翠綠。內餡搭配日式白豆沙，降低甜度，突顯抹茶的茶香與微苦韻味。外皮呈現淡雅的綠色，視覺與味覺的雙重享受。抹茶含豐富兒茶素和茶多酚，具抗氧化功效。特別受到年輕族群和日本遊客喜愛。冷藏食用，抹茶風味更明顯。",
                "category": "麻糬",
                "price": 140.0,
                "stock": 180,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1582716401301-b2407dc7563d?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "6入/盒",
                    "口味": "抹茶",
                    "保存期限": "7天（常溫）",
                    "成分": "花蓮糯米+日本宇治抹茶+白豆沙",
                    "產地": "抹茶粉來自日本宇治",
                    "特色": "清新不膩、富含兒茶素",
                    "建議": "冷藏後抹茶味更濃",
                    "熱量": "約78卡/顆"
                }),
            },
            {
                "name": "芋頭麻糬（6入盒裝）",
                "description": "香濃芋頭控必吃！使用大甲芋頭製作內餡，真材實料、芋香濃郁。芋頭經蒸煮、搗碎後拌入奶油和糖，口感綿密細緻。外皮Q彈、內餡香甜，芋頭顆粒口感豐富。芋頭富含膳食纖維，健康美味。常溫和冷藏各有風味，冷藏後口感更扎實。是芋頭愛好者的最愛！",
                "category": "麻糬",
                "price": 135.0,
                "stock": 150,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1619566636858-adf3ef46400b?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "6入/盒",
                    "口味": "芋頭",
                    "保存期限": "7天（常溫）",
                    "成分": "花蓮糯米+大甲芋頭+奶油+二砂糖",
                    "特色": "真芋頭內餡、富含纖維",
                    "建議": "兩種溫度各有風味",
                    "熱量": "約82卡/顆"
                }),
            },
            {
                "name": "花蓮薯（10入盒裝）",
                "description": "花蓮特產伴手禮，與麻糬齊名！使用優質台農57號地瓜製作，經蒸煮、搗製、成型、烘烤等多道工序。外層包裹紫薯粉，內餡綿密香甜，帶有天然地瓜香氣。口感鬆軟不黏牙、甜度適中，老少咸宜。保存期限較長（30天），適合帶回家慢慢品嚐或分送親友。富含膳食纖維和維生素A，是健康的點心選擇。",
                "category": "糕點",
                "price": 180.0,
                "stock": 150,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1604263439201-171fb8c0fddc?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "10入/盒",
                    "口味": "原味地瓜",
                    "保存期限": "30天（常溫）",
                    "重量": "約420g",
                    "成分": "台農57號地瓜+紫薯粉+砂糖",
                    "特色": "花蓮名產、保存期長",
                    "適合": "帶回家或送禮",
                    "熱量": "約95卡/個"
                }),
            },
            {
                "name": "麻糬冰淇淋（3入）",
                "description": "夏日限定創新商品！Q軟麻糬包裹香濃冰淇淋，冷熱雙重口感、層次豐富。有芒果、草莓、巧克力三種口味可選。外層麻糬冷凍後依然Q彈不硬，內層冰淇淋綿密香甜、奶香濃郁。芒果口味使用台南愛文芒果，草莓口味使用大湖香水草莓，巧克力使用比利時進口巧克力。每顆約60g，適合下午茶點心。需冷凍保存。",
                "category": "冰品",
                "price": 150.0,
                "stock": 100,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "3入/盒（可選3種口味或同口味）",
                    "口味": "芒果/草莓/巧克力",
                    "保存": "冷凍-18°C",
                    "賞味期限": "30天",
                    "特色": "創新口感、夏日限定",
                    "季節": "4-9月供應",
                    "重量": "約180g（60g/顆）",
                    "熱量": "約120卡/顆"
                }),
                "is_featured": True,
            },
            {
                "name": "麻糬禮盒豪華版（18入）",
                "description": "最高規格禮盒！精選六種口味：花生、芝麻、紅豆、抹茶、芋頭、花蓮薯（花蓮薯3入），各3入。三層豪華禮盒包裝，附專屬手提禮袋、賀卡、產品介紹手冊。適合重要節慶送禮：春節、端午、中秋、尾牙、母親節、父親節等。可客製化內容搭配、代寫賀卡、企業logo印刷（大量訂購）。是商務送禮、VIP客戶致贈的最佳選擇。",
                "category": "麻糬",
                "price": 480.0,
                "original_price": 550.0,
                "stock": 80,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1549007994-cb92caebd54b?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "18入（麻糬15+花蓮薯3）",
                    "口味": "6種經典+特色組合",
                    "包裝": "三層豪華禮盒+手提袋",
                    "附贈": "賀卡+產品手冊",
                    "適合": "重要節慶/商務送禮",
                    "可客製": "內容/賀卡/企業logo",
                    "保存期限": "7天",
                    "最低訂購": "10盒可印logo"
                }),
            },
            {
                "name": "麻糬DIY體驗套裝",
                "description": "親子同樂DIY體驗！在家也能做出美味麻糬。套裝包含：糯米粉500g、花生粉300g、芝麻粉200g、紅豆餡300g、製作工具（搗棒、模具）、詳細食譜說明書、教學影片QR Code。簡單3步驟：拌粉→蒸煮→包餡，30分鐘完成。適合親子互動、朋友聚會、學校活動。可製作約20顆麻糬。所有食材皆為曾記麻糬使用的同等級材料。",
                "category": "DIY體驗",
                "price": 380.0,
                "stock": 50,
                "images": json.dumps([
                    "https://images.unsplash.com/photo-1556911073-52527ac43761?w=500"
                ]),
                "specifications": json.dumps({
                    "內容物": "糯米粉+3種內餡+工具+食譜",
                    "可製作": "約20顆麻糬",
                    "難度": "簡單（適合親子）",
                    "時間": "約30-40分鐘",
                    "保存期限": "粉類6個月、餡料3個月",
                    "附贈": "詳細食譜+教學影片",
                    "適合": "親子/朋友聚會/活動",
                    "注意": "需自備蒸鍋"
                }),
            },
        ],
    },
]

print("=" * 80)
print("🎉 開始創建測試商家資料（含商品）...")
print("=" * 80)
print()

created_merchants = 0
created_products = 0

for merchant_data in merchants_data:
    try:
        # 檢查用戶是否已存在
        existing_user = db.query(User).filter(User.email == merchant_data["email"]).first()
        
        if existing_user:
            print(f"⚠️  {merchant_data['merchant_name']} - 用戶已存在")
            # 如果用戶存在，更新商家信息並添加商品
            existing_merchant = db.query(Merchant).filter(Merchant.user_id == existing_user.id).first()
            if existing_merchant:
                # 更新商家圖片和其他信息
                print(f"   正在更新商家信息...")
                existing_merchant.description = merchant_data["description"]
                existing_merchant.logo_url = merchant_data.get("logo_url")
                existing_merchant.cover_image_url = merchant_data.get("cover_image_url")
                existing_merchant.business_hours = merchant_data["business_hours"]
                
                # 為現有商家添加商品
                if "products" in merchant_data:
                    print(f"   正在為現有商家添加商品...")
                    for product_data in merchant_data["products"]:
                        # 檢查商品是否已存在
                        existing_product = db.query(Product).filter(
                            Product.merchant_id == existing_merchant.id,
                            Product.name == product_data["name"]
                        ).first()
                        
                        if not existing_product:
                            product = Product(
                                merchant_id=existing_merchant.id,
                                **product_data
                            )
                            db.add(product)
                            created_products += 1
                db.commit()
                print(f"   ✅ 已更新商家信息並添加 {len(merchant_data.get('products', []))} 個商品")
            print()
            continue
        
        # 創建商家用戶
        user = User(
            email=merchant_data["email"],
            password_hash=get_password_hash(merchant_data["password"]),
            username=merchant_data["username"],
            role="merchant",
            is_active=True,
            is_verified=True
        )
        db.add(user)
        db.flush()
        
        # 創建商家資料
        merchant = Merchant(
            user_id=user.id,
            name=merchant_data["merchant_name"],
            description=merchant_data["description"],
            category=merchant_data["category"],
            phone=merchant_data["phone"],
            address=merchant_data["address"],
            latitude=merchant_data["latitude"],
            longitude=merchant_data["longitude"],
            location=WKTElement(
                f'POINT({merchant_data["longitude"]} {merchant_data["latitude"]})',
                srid=4326
            ),
            business_hours=merchant_data["business_hours"],
            logo_url=merchant_data.get("logo_url"),
            cover_image_url=merchant_data.get("cover_image_url"),
            status="approved",  # 直接核准
            is_active=True,
            rating=4.5,  # 初始評分
            review_count=0
        )
        db.add(merchant)
        db.flush()
        
        # 創建商品資料
        if "products" in merchant_data:
            for product_data in merchant_data["products"]:
                product = Product(
                    merchant_id=merchant.id,
                    **product_data
                )
                db.add(product)
                created_products += 1
        
        db.commit()
        
        created_merchants += 1
        print(f"✅ {merchant_data['merchant_name']}")
        print(f"   📧 Email: {merchant_data['email']}")
        print(f"   🔑 Password: {merchant_data['password']}")
        print(f"   📍 地址: {merchant_data['address']}")
        print(f"   🏷️  分類: {merchant_data['category']}")
        print(f"   📦 商品數: {len(merchant_data.get('products', []))} 個")
        print()
        
    except Exception as e:
        db.rollback()
        print(f"❌ {merchant_data['merchant_name']} - 創建失敗: {str(e)}")
        import traceback
        traceback.print_exc()
        print()

db.close()

print("=" * 80)
print(f"🎊 創建完成！")
print("=" * 80)
print(f"✅ 成功創建 {created_merchants} 家商家")
print(f"✅ 成功創建 {created_products} 個商品")
print()
print("📊 商家統計:")
print(f"   🍜 東大門夜市: 6個美食商品")
print(f"   🏨 太魯閣晶英酒店: 5個服務商品")
print(f"   🏖️  七星潭海景民宿: 5個住宿/體驗商品")
print(f"   🥟 曾記麻糬: 7個伴手禮商品")
print()
print("=" * 80)
print("📝 所有測試帳號密碼都是: merchant123")
print("🌐 請訪問以下網址:")
print("   前端: http://localhost:5173")
print("   API文檔: http://localhost:8000/api/docs")
print("=" * 80)
print()
