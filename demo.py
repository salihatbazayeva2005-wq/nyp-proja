"""
Video demo - compact version for quick completion
Modül tüm özelliklerini gösterir: polimorfizm, subclasslar, abstract metotlar vb.
"""

from .base import VideoVisibility, VideoStatus
from .implementations import StandardVideo, LiveStreamVideo, ShortVideo, VideoService
from .repository import VideoRepository


def demonstrate_polymorphism():
    """POLİMORFİZM - Farklı video türleri"""
    print("\n" + "="*60)
    print("POLİMORFİZM - Farklı Video Türleri")
    print("="*60)
    
    # Farklı türden videolar oluştur
    videos = []
    
    # Standard Video
    standard = StandardVideo(
        video_id="VID_001",
        channel_id="CH_001",
        title="Python Dersleri - Giriş",
        duration_seconds=900,
        has_chapters=True,
        has_subtitles=True
    )
    standard.add_view(5000)
    standard.add_like(450)
    videos.append(standard)
    
    # Live Stream
    livestream = LiveStreamVideo(
        video_id="VID_002",
        channel_id="CH_001",
        title="Canlı Kodlama Seansı",
        is_live=True
    )
    livestream.start_stream()
    livestream.update_viewer_count(250)
    livestream.add_super_chat(50.0)
    videos.append(livestream)
    
    # Short Video
    short = ShortVideo(
        video_id="VID_003",
        channel_id="CH_002",
        title="Hızlı Python İpucu",
        duration_seconds=45
    )
    short.add_view(50000)
    short.add_like(4500)
    short.add_share(500)
    videos.append(short)
    
    print(f"\n🎬 POLİMORFİK LİSTE: {len(videos)} farklı video türü\n")
    
    # POLİMORFİZM: Her subclass kendi implementasyonunu kullanır
    for i, video in enumerate(videos, 1):
        print(f"\n--- Video {i}: {video.__class__.__name__} ---")
        print(f"  Başlık: {video.title}")
        print(f"  Süre: {video.duration_formatted}")
        print(f"  ✓ Doğrulama: {video.validate_video_upload()}")
        print(f"  📊 Etkileşim Skoru: {video.calculate_engagement_score():.2f}/100")
        min_dur, max_dur = video.get_recommended_duration_range()
        print(f"  ⏱️ Önerilen Süre: {min_dur}-{max_dur} saniye")
    
    return videos


def demonstrate_service_operations():
    """Servis katmanı operasyonları"""
    print("\n" + "="*60)
    print("SERVİS KATMANI OPERASYONLARI")
    print("="*60)
    
    repo = VideoRepository.create_in_memory_repository()
    service = VideoService(repo)
    
    # Video yükleme
    video = StandardVideo(
        video_id="SVC_001",
        channel_id="CH_100",
        title="Test Videosu",
        duration_seconds=300
    )
    
    service.upload_video(video)
    service.publish_video("SVC_001")
    
    # İstatistikler
    stats = repo.get_statistics()
    print(f"\n📊 Repository İstatistikleri:")
    print(f"   Toplam Video: {stats['total_videos']}")
    print(f"   İşlem Sayısı: {stats['operation_count']}")


def run_demo():
    """Ana demo fonksiyonu"""
    print("\n╔" + "="*58 + "╗")
    print("║" + " "*15 + "VİDEO YÖNETİM MODÜLÜ - DEMO" + " "*15 + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        videos = demonstrate_polymorphism()
        demonstrate_service_operations()
        
        print("\n" + "="*60)
        print("✅ DEMO TAMAMLANDI")
        print("="*60)
        print("\n📝 Özellikler:")
        print("   - Polimorfizm gösterildi")
        print("   - 3 farklı video türü (Standard, Live, Short)")
        print("   - Abstract metotlar her subclass'ta farklı implement edildi")
        print("   - Servis katmanı ve repository kullanıldı")
        
    except Exception as e:
        print(f"\n❌ Hata: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_demo()
