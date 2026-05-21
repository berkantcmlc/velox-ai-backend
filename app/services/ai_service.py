from app.core.config import settings

def generate_ad_copy(business_name: str, business_type: str, target_audience: str, goal: str) -> dict:
    # Gerçek API bağlandığında bu kısım aktif olacak
    return {
        "google_titles": [
            f"{business_name} - Profesyonel Hizmet",
            f"En İyi {business_type} - Hemen Ara",
            f"{business_name} | Kaliteli & Uygun Fiyat"
        ],
        "google_descriptions": [
            f"{target_audience} için özel {business_type} hizmetleri. {goal} için hemen iletişime geç!",
            f"Profesyonel {business_type} deneyimi. Yüzlerce memnun müşteri. Şimdi randevu al!"
        ],
        "meta_ads": [
            f"✨ {business_name} ile farkı hisset! {target_audience} için özel kampanyalar.",
            f"🎯 {goal} için doğru adres: {business_name}. Şimdi keşfet!",
            f"💫 {business_type} sektöründe güvenilir isim: {business_name}"
        ],
        "instagram_caption": f"✨ {business_name} olarak sizlere en iyi {business_type} hizmetini sunuyoruz!\n\n{goal} için doğru yerdesiniz 🎯\n\n📍 Bizi ziyaret edin\n📞 Hemen arayın\n\n#{business_name.replace(' ', '')} #{business_type.replace(' ', '')} #profesyonel #kalite #hizmet"
    }

def generate_instagram_post(business_name: str, topic: str, tone: str = "profesyonel") -> str:
    return f"""✨ {business_name} | {topic}

{tone.capitalize()} bir yaklaşımla sizlere en iyi deneyimi sunuyoruz.

🌟 Kaliteli hizmet
💎 Uygun fiyatlar  
⭐ Mutlu müşteriler

Daha fazlası için profilimizi takip edin!

#{business_name.replace(' ', '')} #{topic.replace(' ', '')} #kalite #profesyonel #hizmet"""