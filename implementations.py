"""
Video Yönetim Modülü - Implementation Classes

Bu dosya StandardVideo, LiveStreamVideo ve ShortVideo subclass'larını,
entity sınıflarını veservis katmanını içerir.
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from .base import VideoBase, VideoVisibility, VideoStatus, VideoQuality


# =============================================================================
# SUBCLASS 1: StandardVideo (Standart Video)
# =============================================================================

class StandardVideo(VideoBase):
    """
    Standart video içerikleri için sınıf.
    
    Geleneksel video yüklemeleri, vloglar, dersler, incelemeler vb.
    için kullanılır. En yaygın video türüdür.
    
    Attributes:
        has_chapters (bool): Video bölümleri var mı?
        has_subtitles (bool): Altyazı var mı?
        is_series_part (bool): Bir serinin parçası mıdır?
        series_name (Optional[str]): Seri adı
        episode_number (Optional[int]): Bölüm numarası
    """
    
    def __init__(
        self,
        video_id: str,
        channel_id: str,
        title: str,
        duration_seconds: int,
        has_chapters: bool = False,
        has_subtitles: bool = False,
        is_series_part: bool = False,
        **kwargs
    ):
        """
        StandardVideo constructor
        
        Args:
            video_id: Benzersiz video kimliği
            channel_id: Kanal kimliği
            title: Video başlığı
            duration_seconds: Video süresi (saniye)
            has_chapters: Video bölümleri var mı?
            has_subtitles: Altyazı var mı?
            is_series_part: Bir serinin parçası mı?
            **kwargs: Diğer base class parametreleri
        """
        super().__init__(video_id, channel_id, title, duration_seconds, **kwargs)
        self._has_chapters = has_chapters
        self._has_subtitles = has_subtitles
        self._is_series_part = is_series_part
        self._series_name: Optional[str] = None
        self._episode_number: Optional[int] = None
        self._chapters: List[Dict[str, Any]] = []
        self._watch_time_percentage = 0.0
        self._unique_viewers = 0
    
    @property
    def has_chapters(self) -> bool:
        """Video bölümleri var mı?"""
        return self._has_chapters
    
    @property
    def has_subtitles(self) -> bool:
        """Altyazı var mı?"""
        return self._has_subtitles
    
    def validate_video_upload(self) -> bool:
        """
        Standart video yükleme kurallarını doğrular.
        
        Kurallar:
        - Video süresi en az 1 saniye olmalı
        - Video süresi en fazla 12 saat (43200 saniye) olmalı
        - Başlık geçerli olmalı
        
        Returns:
            bool: Doğrulama başarılı ise True
        """
        # Süre kontrolü
        if self._duration_seconds < 1:
            print("Doğrulama hatası: Video süresi en az 1 saniye olmalı")
            return False
        
        if self._duration_seconds > 43200:  # 12 saat
            print("Doğrulama hatası: Video süresi en fazla 12 saat olabilir")
            return False
        
        # Başlık kontrolü
        if not self.validate_video_title(self._title):
            print("Doğrulama hatası: Geçersiz video başlığı")
            return False
        
        print(f"✓ Standart video '{self._title}' doğrulandı")
        return True
    
    def calculate_engagement_score(self) -> float:
        """
        Standart video için etkileşim skorunu hesaplar.
        
        Kriterler:
        - Görüntülenme sayısı (25 puan)
        - Beğeni oranı (25 puan)
        - Yorum sayısı (20 puan)
        - İzlenme süresi yüzdesi (20 puan)
        - Altyazı/bölüm bonusu (10 puan)
        
        Returns:
            float: 0.0 - 100.0 arası etkileşim skoru
        """
        score = 0.0
        
        # Görüntülenme puanı (25 puan max)
        if self._view_count >= 1000000:  # 1M+
            score += 25
        elif self._view_count >= 100000:  # 100K+
            score += 20
        elif self._view_count >= 10000:  # 10K+
            score += 15
        elif self._view_count >= 1000:  # 1K+
            score += 10
        else:
            score += (self._view_count / 1000) * 10
        
        # Beğeni oranı (25 puan max)
        like_ratio = self.get_like_ratio()
        if like_ratio >= 95:
            score += 25
        elif like_ratio >= 90:
            score += 20
        elif like_ratio >= 80:
            score += 15
        elif like_ratio >= 70:
            score += 10
        else:
            score += (like_ratio / 70) * 10
        
        # Yorum sayısı (20 puan max)
        if self._comment_count >= 10000:
            score += 20
        elif self._comment_count >= 1000:
            score += 15
        elif self._comment_count >= 100:
            score += 10
        else:
            score += (self._comment_count / 100) * 10
        
        # İzlenme süresi yüzdesi (20 puan max)
        score += (self._watch_time_percentage / 100) * 20
        
        # Altyazı ve bölüm bonusu (10 puan max)
        if self._has_subtitles:
            score += 5
        if self._has_chapters:
            score += 5
        
        return min(score, 100.0)
    
    def get_recommended_duration_range(self) -> tuple[int, int]:
        """
        Standart video için önerilen süre aralığı.
        
        Returns:
            tuple[int, int]: (60, 3600) - 1 dakika ile 1 saat arası
        """
        return (60, 3600)
    
    def add_chapter(self, timestamp_seconds: int, title: str, description: str = ""):
        """
        Video bölümü ekler.
        
        Args:
            timestamp_seconds: Bölüm başlangıç zamanı (saniye)
            title: Bölüm başlığı
            description: Bölüm açıklaması
        """
        if timestamp_seconds < 0 or timestamp_seconds >= self._duration_seconds:
            raise ValueError("Geçersiz zaman damgası")
        
        chapter = {
            'timestamp': timestamp_seconds,
            'title': title,
            'description': description
        }
        self._chapters.append(chapter)
        self._has_chapters = True
        
        # Zamana göre sırala
        self._chapters.sort(key=lambda x: x['timestamp'])
    
    def set_as_series_part(self, series_name: str, episode_number: int):
        """
        Videoyu bir serinin parçası olarak işaretler.
        
        Args:
            series_name: Seri adı
            episode_number: Bölüm numarası
        """
        self._is_series_part = True
        self._series_name = series_name
        self._episode_number = episode_number
    
    def update_watch_time(self, percentage: float):
        """
        Ortalama izlenme süresi yüzdesini günceller.
        
        Args:
            percentage: İzlenme yüzdesi (0-100)
        """
        if not 0 <= percentage <= 100:
            raise ValueError("İzlenme yüzdesi 0-100 arası olmalı")
        
        self._watch_time_percentage = percentage
    
    def get_video_stats(self) -> Dict[str, Any]:
        """Detaylı video istatistiklerini döndürür"""
        base_stats = self.to_dict()
        base_stats.update({
            'video_type': 'standard',
            'has_chapters': self._has_chapters,
            'has_subtitles': self._has_subtitles,
            'chapter_count': len(self._chapters),
            'is_series_part': self._is_series_part,
            'series_name': self._series_name,
            'episode_number': self._episode_number,
            'watch_time_percentage': round(self._watch_time_percentage, 2),
            'engagement_score': round(self.calculate_engagement_score(), 2)
        })
        return base_stats


# =============================================================================
# SUBCLASS 2: LiveStreamVideo (Canlı Yayın)
# =============================================================================

class LiveStreamVideo(VideoBase):
    """
    Canlı yayın videoları için sınıf.
    
    Gerçek zamanlı canlı yayınlar, stream'ler için kullanılır.
    Yayın bittikten sonra da video olarak saklanabilir.
    
    Attributes:
        is_live (bool): Şu an canlı mı?
        scheduled_start_time (Optional[datetime]): Planlanmış başlangıç zamanı
        actual_start_time (Optional[datetime]): Gerçek başlangıç zamanı
        end_time (Optional[datetime]): Bitiş zamanı
        peak_concurrent_viewers (int): Maksimum eşzamanlı izleyici sayısı
        current_viewers (int): Mevcut izleyici sayısı
        super_chat_enabled (bool): Süper sohbet etkin mi?
        total_super_chat_revenue (float): Toplam süper sohbet geliri
    """
    
    def __init__(
        self,
        video_id: str,
        channel_id: str,
        title: str,
        duration_seconds: int = 0,  # Canlı yayın başlarken süre bilinmez
        is_live: bool = False,
        super_chat_enabled: bool = True,
        **kwargs
    ):
        """
        LiveStreamVideo constructor
        
        Args:
            video_id: Benzersiz video kimliği
            channel_id: Kanal kimliği
            title: Yayın başlığı
            duration_seconds: Yayın süresi (başlangıçta 0)
            is_live: Şu an canlı mı?
            super_chat_enabled: Süper sohbet etkin mi?
            **kwargs: Diğer base class parametreleri
        """
        super().__init__(video_id, channel_id, title, duration_seconds, **kwargs)
        self._is_live = is_live
        self._super_chat_enabled = super_chat_enabled
        self._scheduled_start_time: Optional[datetime] = None
        self._actual_start_time: Optional[datetime] = None
        self._end_time: Optional[datetime] = None
        self._peak_concurrent_viewers = 0
        self._current_viewers = 0
        self._total_super_chat_revenue = 0.0
        self._chat_message_count = 0
        self._stream_quality = VideoQuality.HD_720P
    
    @property
    def is_live(self) -> bool:
        """Canlı yayın aktif mi?"""
        return self._is_live
    
    @property
    def current_viewers(self) -> int:
        """Mevcut izleyici sayısı"""
        return self._current_viewers
    
    @property
    def peak_viewers(self) -> int:
        """Maksimum izleyici sayısı"""
        return self._peak_concurrent_viewers
    
    def validate_video_upload(self) -> bool:
        """
        Canlı yayın başlatma kurallarını doğrular.
        
        Kurallar:
        - Başlık geçerli olmalı
        - Stream kalitesi en az 720p olmalı
        
        Returns:
            bool: Doğrulama başarılı ise True
        """
        # Başlık kontrolü
        if not self.validate_video_title(self._title):
            print("Doğrulama hatası: Geçersiz yayın başlığı")
            return False
        
        # Minimum kalite kontrolü
        quality_order = list(VideoQuality)
        min_quality_index = quality_order.index(VideoQuality.HD_720P)
        stream_quality_index = quality_order.index(self._stream_quality)
        
        if stream_quality_index < min_quality_index:
            print("Doğrulama hatası: Canlı yayın kalitesi en az 720p olmalı")
            return False
        
        print(f"✓ Canlı yayın '{self._title}' doğrulandı")
        return True
    
    def calculate_engagement_score(self) -> float:
        """
        Canlı yayın için etkileşim skorunu hesaplar.
        
        Kriterler:
        - Maksimum eşzamanlı izleyici (35 puan)
        - Sohbet mesaj sayısı (25 puan)
        - Süper sohbet geliri (20 puan)
        - Yayın süresi (15 puan)
        - Beğeni oranı (5 puan)
        
        Returns:
            float: 0.0 - 100.0 arası etkileşim skoru
        """
        score = 0.0
        
        # Maksimum izleyici (35 puan max)
        if self._peak_concurrent_viewers >= 10000:
            score += 35
        elif self._peak_concurrent_viewers >= 1000:
            score += 25
        elif self._peak_concurrent_viewers >= 100:
            score += 15
        else:
            score += (self._peak_concurrent_viewers / 100) * 15
        
        # Sohbet mesajları (25 puan max)
        if self._chat_message_count >= 50000:
            score += 25
        elif self._chat_message_count >= 5000:
            score += 20
        elif self._chat_message_count >= 500:
            score += 15
        else:
            score += (self._chat_message_count / 500) * 15
        
        # Süper sohbet geliri (20 puan max)
        if self._total_super_chat_revenue >= 1000:
            score += 20
        elif self._total_super_chat_revenue >= 100:
            score += 15
        elif self._total_super_chat_revenue >= 10:
            score += 10
        else:
            score += (self._total_super_chat_revenue / 10) * 10
        
        # Yayın süresi (15 puan max) - daha uzun yayınlar daha iyi
        duration_minutes = self._duration_seconds / 60
        if duration_minutes >= 120:  # 2+ saat
            score += 15
        elif duration_minutes >= 60:  # 1+ saat
            score += 10
        elif duration_minutes >= 30:
            score += 5
        else:
            score += (duration_minutes / 30) * 5
        
        # Beğeni oranı (5 puan max)
        like_ratio = self.get_like_ratio()
        score += (like_ratio / 100) * 5
        
        return min(score, 100.0)
    
    def get_recommended_duration_range(self) -> tuple[int, int]:
        """
        Canlı yayın için önerilen süre aralığı.
        
        Returns:
            tuple[int, int]: (300, 14400) - 5 dakika ile 4 saat arası
        """
        return (300, 14400)
    
    def start_stream(self):
        """Canlı yayını başlatır"""
        if self._is_live:
            raise ValueError("Yayın zaten başlamış")
        
        self._is_live = True
        self._actual_start_time = datetime.now()
        self._status = VideoStatus.PUBLISHED
        self._visibility = VideoVisibility.PUBLIC
        print(f"🔴 CANLI: '{self._title}' yayını başladı")
    
    def end_stream(self):
        """Canlı yayını sonlandırır"""
        if not self._is_live:
            raise ValueError("Yayın zaten bitmış")
        
        self._is_live = False
        self._end_time = datetime.now()
        
        # Süreyi hesapla
        if self._actual_start_time:
            duration = self._end_time - self._actual_start_time
            self._duration_seconds = int(duration.total_seconds())
        
        self._current_viewers = 0
        print(f"⏹️ '{self._title}' yayını sona erdi - Süre: {self.duration_formatted}")
    
    def update_viewer_count(self, count: int):
        """
        Mevcut izleyici sayısını günceller.
        
        Args:
            count: Yeni izleyici sayısı
        """
        if count < 0:
            raise ValueError("İzleyici sayısı negatif olamaz")
        
        self._current_viewers = count
        
        # Peak güncelle
        if count > self._peak_concurrent_viewers:
            self._peak_concurrent_viewers = count
    
    def add_super_chat(self, amount: float):
        """
        Süper sohbet geliri ekler.
        
        Args:
            amount: Gelir miktarı
        """
        if not self._super_chat_enabled:
            raise ValueError("Süper sohbet bu yayında etkin değil")
        
        if amount <= 0:
            raise ValueError("Miktar pozitif olmalı")
        
        self._total_super_chat_revenue += amount
    
    def add_chat_message(self, count: int = 1):
        """
        Sohbet mesaj sayısını artırır.
        
        Args:
            count: Eklenecek mesaj sayısı
        """
        self._chat_message_count += count
    
    def schedule_stream(self, start_time: datetime):
        """
        Yayını zamanlar.
        
        Args:
            start_time: Başlangıç zamanı
        """
        if start_time <= datetime.now():
            raise ValueError("Başlangıç zamanı gelecekte olmalı")
        
        self._scheduled_start_time = start_time
        self._visibility = VideoVisibility.SCHEDULED
        print(f"📅 Yayın zamanlandı: {start_time.strftime('%Y-%m-%d %H:%M')}")
    
    def get_video_stats(self) -> Dict[str, Any]:
        """Detaylı canlı yayın istatistiklerini döndürür"""
        base_stats = self.to_dict()
        base_stats.update({
            'video_type': 'livestream',
            'is_live': self._is_live,
            'peak_concurrent_viewers': self._peak_concurrent_viewers,
            'current_viewers': self._current_viewers if self._is_live else 0,
            'super_chat_enabled': self._super_chat_enabled,
            'total_super_chat_revenue': round(self._total_super_chat_revenue, 2),
            'chat_message_count': self._chat_message_count,
            'scheduled_start_time': self._scheduled_start_time.isoformat() if self._scheduled_start_time else None,
            'actual_start_time': self._actual_start_time.isoformat() if self._actual_start_time else None,
            'end_time': self._end_time.isoformat() if self._end_time else None,
            'engagement_score': round(self.calculate_engagement_score(), 2)
        })
        return base_stats


# =============================================================================
# SUBCLASS 3: ShortVideo (Kısa Video - Shorts/TikTok tarzı)
# =============================================================================

class ShortVideo(VideoBase):
    """
    Kısa form video içerikleri için sınıf.
    
    YouTube Shorts, TikTok, Instagram Reels tarzı kısa videolar için kullanılır.
    Maksimum 60 saniye sürer ve mobil odaklıdır.
    
    Attributes:
        is_vertical (bool): Dikey format mı? (9:16)
        loop_count (int): Loop (tekrar) sayısı
        is_viral (bool): Viral olmuş mu?
        share_count (int): Paylaşım sayısı
        stitch_count (int): Stitch (birleştirme) sayısı
    """
    
    def __init__(
        self,
        video_id: str,
        channel_id: str,
        title: str,
        duration_seconds: int,
        is_vertical: bool = True,
        **kwargs
    ):
        """
        ShortVideo constructor
        
        Args:
            video_id: Benzersiz video kimliği
            channel_id: Kanal kimliği
            title: Video başlığı
            duration_seconds: Video süresi (max 60 saniye)
            is_vertical: Dikey format mı?
            **kwargs: Diğer base class parametreleri
        """
        super().__init__(video_id, channel_id, title, duration_seconds, **kwargs)
        self._is_vertical = is_vertical
        self._loop_count = 0
        self._is_viral = False
        self._share_count = 0
        self._stitch_count = 0
        self._soundtrack_name: Optional[str] = None
    
    @property
    def is_vertical(self) -> bool:
        """Dikey format mı?"""
        return self._is_vertical
    
    @property
    def is_viral(self) -> bool:
        """Viral olmuş mu?"""
        return self._is_viral
    
    @property
    def share_count(self) -> int:
        """Paylaşım sayısı"""
        return self._share_count
    
    def validate_video_upload(self) -> bool:
        """
        Kısa video yükleme kurallarını doğrular.
        
        Kurallar:
        - Video süresi en az 1 saniye olmalı
        - Video süresi en fazla 60 saniye olmalı
        - Başlık geçerli olmalı
        
        Returns:
            bool: Doğrulama başarılı ise True
        """
        # Süre kontrolü - Shorts için katı kural
        if self._duration_seconds < 1:
            print("Doğrulama hatası: Video süresi en az 1 saniye olmalı")
            return False
        
        if self._duration_seconds > 60:
            print("Doğrulama hatası: Kısa videolar en fazla 60 saniye olabilir")
            return False
        
        # Başlık kontrolü
        if not self.validate_video_title(self._title):
            print("Doğrulama hatası: Geçersiz video başlığı")
            return False
        
        print(f"✓ Kısa video '{self._title}' doğrulandı ({self._duration_seconds}s)")
        return True
    
    def calculate_engagement_score(self) -> float:
        """
        Kısa video için etkileşim skorunu hesaplar.
        
        Kriterler:
        - Loop (tekrar izlenme) sayısı (30 puan)
        - Paylaşım sayısı (25 puan)
        - Beğeni oranı (20 puan)
        - Görüntülenme sayısı (15 puan)
        - Stitch sayısı (10 puan)
        
        Returns:
            float: 0.0 - 100.0 arası etkileşim skoru
        """
        score = 0.0
        
        # Loop sayısı (30 puan max) - Shorts için çok önemli
        if self._loop_count >= 100000:
            score += 30
        elif self._loop_count >= 10000:
            score += 25
        elif self._loop_count >= 1000:
            score += 20
        else:
            score += (self._loop_count / 1000) * 20
        
        # Paylaşım sayısı (25 puan max)
        if self._share_count >= 10000:
            score += 25
        elif self._share_count >= 1000:
            score += 20
        elif self._share_count >= 100:
            score += 15
        else:
            score += (self._share_count / 100) * 15
        
        # Beğeni oranı (20 puan max)
        like_ratio = self.get_like_ratio()
        score += (like_ratio / 100) * 20
        
        # Görüntülenme (15 puan max)
        if self._view_count >= 10000000:  # 10M+
            score += 15
        elif self._view_count >= 1000000:  # 1M+
            score += 12
        elif self._view_count >= 100000:  # 100K+
            score += 8
        else:
            score += (self._view_count / 100000) * 8
        
        # Stitch sayısı (10 puan max)
        if self._stitch_count >= 1000:
            score += 10
        elif self._stitch_count >= 100:
            score += 7
        elif self._stitch_count >= 10:
            score += 5
        else:
            score += (self._stitch_count / 10) * 5
        
        return min(score, 100.0)
    
    def get_recommended_duration_range(self) -> tuple[int, int]:
        """
        Kısa video için önerilen süre aralığı.
        
        Returns:
            tuple[int, int]: (15, 60) - 15 ile 60 saniye arası
        """
        return (15, 60)
    
    def add_loop(self, count: int = 1):
        """
        Loop sayısını artırır.
        
        Args:
            count: Eklenecek loop sayısı
        """
        self._loop_count += count
    
    def add_share(self, count: int = 1):
        """
        Paylaşım sayısını artırır.
        
        Args:
            count: Eklenecek paylaşım sayısı
        """
        self._share_count += count
        
        # Viral kontrolü yap
        self._check_viral_status()
    
    def add_stitch(self, count: int = 1):
        """
        Stitch sayısını artırır.
        
        Args:
            count: Eklenecek stitch sayısı
        """
        self._stitch_count += count
    
    def set_soundtrack(self, soundtrack_name: str):
        """
        Video müziğini/ses efektini ayarlar.
        
        Args:
            soundtrack_name: Müzik/ses adı
        """
        self._soundtrack_name = soundtrack_name
    
    def _check_viral_status(self):
        """Viral durumunu kontrol eder"""
        # Viral kriterleri:
        # - 1M+ görüntülenme
        # - 10K+ paylaşım
        # - %90+ beğeni oranı
        
        if (self._view_count >= 1000000 and 
            self._share_count >= 10000 and 
            self.get_like_ratio() >= 90):
            if not self._is_viral:
                self._is_viral = True
                print(f"🔥 VİRAL! '{self._title}' viral oldu!")
    
    def get_video_stats(self) -> Dict[str, Any]:
        """Detaylı kısa video istatistiklerini döndürür"""
        base_stats = self.to_dict()
        base_stats.update({
            'video_type': 'short',
            'is_vertical': self._is_vertical,
            'loop_count': self._loop_count,
            'share_count': self._share_count,
            'stitch_count': self._stitch_count,
            'is_viral': self._is_viral,
            'soundtrack_name': self._soundtrack_name,
            'engagement_score': round(self.calculate_engagement_score(), 2)
        })
        return base_stats


# =============================================================================
# ENTITY CLASSES - Video yönetimi için yardımcı sınıflar
# =============================================================================

@dataclass
class VideoAnalytics:
    """Video analitik verileri için veri sınıfı"""
    video_id: str
    date: datetime
    impressions: int = 0
    click_through_rate: float = 0.0
    average_view_duration: int = 0
    traffic_source_youtube_search: int = 0
    traffic_source_suggested: int = 0
    traffic_source_external: int = 0
    traffic_source_browse: int = 0
    audience_retention_percentage: float = 0.0
    
    def get_total_traffic(self) -> int:
        """Toplam trafik kaynaklarını döndürür"""
        return (
            self.traffic_source_youtube_search +
            self.traffic_source_suggested +
            self.traffic_source_external +
            self.traffic_source_browse
        )


@dataclass
class VideoMetadata:
    """Video metadata bilgileri"""
    video_id: str
    upload_date: datetime
    file_format: str = "mp4"
    codec: str = "H.264"
    bitrate_kbps: int = 0
    frame_rate: int = 30
    aspect_ratio: str = "16:9"
    color_space: str = "SDR"
    audio_codec: str = "AAC"
    
    def is_hdr(self) -> bool:
        """HDR video mu?"""
        return self.color_space in ["HDR10", "HDR10+", "Dolby Vision"]


# =============================================================================
# SERVICE LAYER - İş Kuralları ve Operasyonlar
# =============================================================================

class VideoService:
    """
    Video yönetimi için servis katmanı.
    
    Bu sınıf, video oluşturma, yayınlama, arama ve diğer iş kurallarını yönetir.
    Repository ile etkileşime girer.
    """
    
    def __init__(self, repository):
        """
        VideoService constructor
        
        Args:
            repository: Video repository instance
        """
        self.repository = repository
    
    def upload_video(self, video: VideoBase) -> bool:
        """
        Yeni video yükler.
        
        Args:
            video: Yüklenecek video instance'ı
        
        Returns:
            bool: Başarılı ise True
        """
        # Doğrulama
        if not video.validate_video_upload():
            print("❌ Video yüklenemedi: Doğrulama başarısız")
            return False
        
        # Status'u processing yap
        video.status = VideoStatus.PROCESSING
        
        # Repository'ye kaydet
        if self.repository.save(video):
            print(f"✅ Video başarıyla yüklendi: {video.title} (ID: {video.video_id})")
            return True
        
        return False
    
    def publish_video(self, video_id: str) -> bool:
        """
        Videoyu yayınlar.
        
        Args:
            video_id: Yayınlanacak video ID'si
        
        Returns:
            bool: Başarılı ise True
        """
        video = self.repository.find_by_id(video_id)
        if not video:
            print(f"❌ Video bulunamadı: {video_id}")
            return False
        
        try:
            video.publish()
            self.repository.update(video)
            print(f"✅ Video yayınlandı: {video.title}")
            return True
        except Exception as e:
            print(f"❌ Yayınlama hatası: {e}")
            return False
    
    def block_video(self, video_id: str, reason: str) -> bool:
        """
        Videoyu engeller.
        
        Args:
            video_id: Engellenecek video ID'si
            reason: Engelleme nedeni
        
        Returns:
            bool: Başarılı ise True
        """
        video = self.repository.find_by_id(video_id)
        if not video:
            print(f"❌ Video bulunamadı: {video_id}")
            return False
        
        video.block(reason)
        self.repository.update(video)
        print(f"✅ Video engellendi: {video.title}")
        return True
    
    def delete_video(self, video_id: str) -> bool:
        """
        Videoyu siler.
        
        Args:
            video_id: Silinecek video ID'si
        
        Returns:
            bool: Başarılı ise True
        """
        return self.repository.delete(video_id)
    
    def search_videos_by_title(self, query: str) -> List[VideoBase]:
        """
        Başlığa göre video arar.
        
        Args:
            query: Arama sorgusu
        
        Returns:
            List[VideoBase]: Bulunan videolar
        """
        all_videos = self.repository.find_all()
        query_lower = query.lower()
        return [v for v in all_videos if query_lower in v.title.lower()]
    
    def get_videos_by_channel(self, channel_id: str) -> List[VideoBase]:
        """
        Kanala göre videoları listeler.
        
        Args:
            channel_id: Kanal ID'si
        
        Returns:
            List[VideoBase]: Kanaldaki videolar
        """
        return self.repository.find_by_channel(channel_id)
    
    def get_videos_by_status(self, status: VideoStatus) -> List[VideoBase]:
        """
        Duruma göre videoları listeler.
        
        Args:
            status: Video durumu
        
        Returns:
            List[VideoBase]: Durumdaki videolar
        """
        return self.repository.find_by_status(status)
    
    def get_trending_videos(self) -> List[VideoBase]:
        """Trend videoları döndürür"""
        all_videos = self.repository.find_all()
        return [v for v in all_videos if v.is_trending()]
    
    def get_viral_shorts(self) -> List[ShortVideo]:
        """Viral kısa videoları döndürür"""
        all_videos = self.repository.find_all()
        return [v for v in all_videos if isinstance(v, ShortVideo) and v.is_viral]
    
    def process_video_views(self, video_id: str, view_count: int) -> bool:
        """
        Video görüntülenme sayısını işler.
        
        Args:
            video_id: Video ID'si
            view_count: Eklenecek görüntülenme sayısı
        
        Returns:
            bool: Başarılı ise True
        """
        video = self.repository.find_by_id(video_id)
        if not video:
            return False
        
        video.add_view(view_count)
        self.repository.update(video)
        return True
    
    def update_video_metadata(
        self,
        video_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        visibility: Optional[VideoVisibility] = None
    ) -> bool:
        """
        Video metadata'sını günceller.
        
        Args:
            video_id: Güncellenecek video ID'si
            title: Yeni başlık (opsiyonel)
            description: Yeni açıklama (opsiyonel)
            visibility: Yeni görünürlük (opsiyonel)
        
        Returns:
            bool: Başarılı ise True
        """
        video = self.repository.find_by_id(video_id)
        if not video:
            print(f"❌ Video bulunamadı: {video_id}")
            return False
        
        try:
            if title:
                video.title = title
            if description is not None:
                video.description = description
            if visibility:
                video.visibility = visibility
            
            self.repository.update(video)
            print(f"✅ Video metadata güncellendi: {video.title}")
            return True
        except Exception as e:
            print(f"❌ Güncelleme hatası: {e}")
            return False
    
    @staticmethod
    def generate_video_report(video: VideoBase) -> str:
        """
        Video raporu oluşturur.
        
        Args:
            video: Rapor oluşturulacak video
        
        Returns:
            str: Formatlı rapor metni
        """
        report = f"""
========================================
VİDEO RAPORU
========================================
Video Başlığı: {video.title}
Video ID: {video.video_id}
Tür: {video.__class__.__name__}
Kanal ID: {video.channel_id}
Süre: {video.duration_formatted}
Durum: {video.status.value}
Görünürlük: {video.visibility.value}
----------------------------------------
İstatistikler:
  Görüntülenme: {video.view_count:,}
  Beğeni: {video.like_count:,}
  Beğenmeme: {video.dislike_count:,}
  Yorum: {video.comment_count:,}
  Beğeni Oranı: {video.get_like_ratio():.2f}%
  Etkileşim Oranı: {video.get_engagement_rate():.2f}%
----------------------------------------
Etkileşim Skoru: {video.calculate_engagement_score():.2f}/100
Trend: {'Evet ✓' if video.is_trending() else 'Hayır'}
----------------------------------------
Oluşturulma: {video.created_at.strftime('%Y-%m-%d %H:%M')}
Yayınlanma: {video.published_at.strftime('%Y-%m-%d %H:%M') if video.published_at else 'Henüz yayınlanmadı'}
========================================
        """
        return report
