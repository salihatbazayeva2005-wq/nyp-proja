"""
Video Yönetim Modülü - Base Class Tanımlaması

Bu modül, video platformundaki videoların temel yapısını tanımlar.
ABC (Abstract Base Class) kullanarak polimorfizm ve soyutlama prensiplerini uygular.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum


class VideoVisibility(Enum):
    """Video görünürlük durumlarını temsil eden enum sınıfı"""
    PUBLIC = "public"
    PRIVATE = "private"
    UNLISTED = "unlisted"
    MEMBERS_ONLY = "members_only"
    SCHEDULED = "scheduled"


class VideoStatus(Enum):
    """Video işlem durumlarını temsil eden enum sınıfı"""
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    PUBLISHED = "published"
    BLOCKED = "blocked"
    DEMONETIZED = "demonetized"
    AGE_RESTRICTED = "age_restricted"
    DELETED = "deleted"
    FAILED = "failed"


class VideoQuality(Enum):
    """Video kalite seviyelerini temsil eden enum sınıfı"""
    SD_360P = "360p"
    SD_480P = "480p"
    HD_720P = "720p"
    FULL_HD_1080P = "1080p"
    QHD_1440P = "1440p"
    UHD_4K = "2160p"
    UHD_8K = "4320p"


class VideoBase(ABC):
    """
    Tüm video türleri için temel soyut sınıf.
    
    Bu sınıf, platformdaki tüm video türlerinin ortak özelliklerini ve
    davranışlarını tanımlar. Alt sınıflar bu sınıftan türetilmelidir ve
    soyut metotları implement etmelidir.
    
    Attributes:
        video_id (str): Benzersiz video kimliği
        channel_id (str): Videonun yayınlandığı kanal kimliği
        title (str): Video başlığı
        duration_seconds (int): Video süresi (saniye)
        visibility (VideoVisibility): Görünürlük durumu
        status (VideoStatus): İşlem durumu
        created_at (datetime): Oluşturulma tarihi
        updated_at (datetime): Son güncellenme tarihi
        published_at (Optional[datetime]): Yayınlanma tarihi
        description (str): Video açıklaması
        thumbnail_url (Optional[str]): Thumbnail resmi URL'i
        view_count (int): Görüntülenme sayısı
        like_count (int): Beğeni sayısı
        dislike_count (int): Beğenmeme sayısı
        comment_count (int): Yorum sayısı
        tags (List[str]): Video etiketleri
        category (str): Video kategorisi
        language (str): Video dili
        max_quality (VideoQuality): Maksimum kalite
    """
    
    def __init__(
        self,
        video_id: str,
        channel_id: str,
        title: str,
        duration_seconds: int,
        visibility: VideoVisibility = VideoVisibility.PRIVATE,
        status: VideoStatus = VideoStatus.UPLOADED,
        description: str = "",
        category: str = "General",
        language: str = "tr"
    ):
        """
        VideoBase constructor
        
        Args:
            video_id: Benzersiz video kimliği
            channel_id: Kanal kimliği
            title: Video başlığı
            duration_seconds: Video süresi (saniye)
            visibility: Görünürlük durumu
            status: İşlem durumu
            description: Video açıklaması
            category: Video kategorisi
            language: Video dili
        """
        self._video_id = video_id
        self._channel_id = channel_id
        self._title = title
        self._duration_seconds = duration_seconds
        self._visibility = visibility
        self._status = status
        self._description = description
        self._category = category
        self._language = language
        
        # Otomatik oluşturulan alanlar
        self._created_at = datetime.now()
        self._updated_at = datetime.now()
        self._published_at: Optional[datetime] = None
        self._thumbnail_url: Optional[str] = None
        self._view_count = 0
        self._like_count = 0
        self._dislike_count = 0
        self._comment_count = 0
        self._tags: List[str] = []
        self._max_quality = VideoQuality.HD_720P
        self._file_size_mb = 0.0
        self._is_monetized = False
    
    # =============================================================================
    # PROPERTY'LER - Encapsulation
    # =============================================================================
    
    @property
    def video_id(self) -> str:
        """Video ID'sini döndürür (read-only)"""
        return self._video_id
    
    @property
    def channel_id(self) -> str:
        """Kanal ID'sini döndürür (read-only)"""
        return self._channel_id
    
    @property
    def title(self) -> str:
        """Video başlığını döndürür"""
        return self._title
    
    @title.setter
    def title(self, value: str):
        """Video başlığını günceller"""
        if not value or len(value.strip()) == 0:
            raise ValueError("Video başlığı boş olamaz")
        if len(value) > 200:
            raise ValueError("Video başlığı 200 karakterden uzun olamaz")
        self._title = value.strip()
        self._updated_at = datetime.now()
    
    @property
    def duration_seconds(self) -> int:
        """Video süresini döndürür"""
        return self._duration_seconds
    
    @property
    def duration_formatted(self) -> str:
        """Formatlanmış video süresi (HH:MM:SS)"""
        hours = self._duration_seconds // 3600
        minutes = (self._duration_seconds % 3600) // 60
        seconds = self._duration_seconds % 60
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes:02d}:{seconds:02d}"
    
    @property
    def visibility(self) -> VideoVisibility:
        """Görünürlük durumunu döndürür"""
        return self._visibility
    
    @visibility.setter
    def visibility(self, value: VideoVisibility):
        """Görünürlük durumunu günceller"""
        if not isinstance(value, VideoVisibility):
            raise ValueError("Geçersiz görünürlük türü")
        self._visibility = value
        self._updated_at = datetime.now()
    
    @property
    def status(self) -> VideoStatus:
        """İşlem durumunu döndürür"""
        return self._status
    
    @status.setter
    def status(self, value: VideoStatus):
        """İşlem durumunu günceller"""
        if not isinstance(value, VideoStatus):
            raise ValueError("Geçersiz durum türü")
        self._status = value
        self._updated_at = datetime.now()
    
    @property
    def description(self) -> str:
        """Video açıklamasını döndürür"""
        return self._description
    
    @description.setter
    def description(self, value: str):
        """Video açıklamasını günceller"""
        if len(value) > 10000:
            raise ValueError("Açıklama 10000 karakterden uzun olamaz")
        self._description = value
        self._updated_at = datetime.now()
    
    @property
    def view_count(self) -> int:
        """Görüntülenme sayısını döndürür"""
        return self._view_count
    
    @property
    def like_count(self) -> int:
        """Beğeni sayısını döndürür"""
        return self._like_count
    
    @property
    def dislike_count(self) -> int:
        """Beğenmeme sayısını döndürür"""
        return self._dislike_count
    
    @property
    def comment_count(self) -> int:
        """Yorum sayısını döndürür"""
        return self._comment_count
    
    @property
    def created_at(self) -> datetime:
        """Oluşturulma tarihini döndürür"""
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        """Son güncellenme tarihini döndürür"""
        return self._updated_at
    
    @property
    def published_at(self) -> Optional[datetime]:
        """Yayınlanma tarihini döndürür"""
        return self._published_at
    
    @property
    def tags(self) -> List[str]:
        """Etiketleri döndürür"""
        return self._tags.copy()
    
    @property
    def max_quality(self) -> VideoQuality:
        """Maksimum kaliteyi döndürür"""
        return self._max_quality
    
    @max_quality.setter
    def max_quality(self, value: VideoQuality):
        """Maksimum kaliteyi günceller"""
        if not isinstance(value, VideoQuality):
            raise ValueError("Geçersiz kalite türü")
        self._max_quality = value
        self._updated_at = datetime.now()
    
    @property
    def is_monetized(self) -> bool:
        """Para kazanma etkin mi?"""
        return self._is_monetized
    
    @is_monetized.setter
    def is_monetized(self, value: bool):
        """Para kazanma durumunu günceller"""
        self._is_monetized = value
        self._updated_at = datetime.now()
    
    # =============================================================================
    # ABSTRACT METOTLAR - Alt sınıflar tarafından implement edilmeli
    # =============================================================================
    
    @abstractmethod
    def validate_video_upload(self) -> bool:
        """
        Video yükleme kurallarını doğrular.
        
        Her video türünün kendi doğrulama kuralları olabilir.
        Örneğin: Short videolar max 60 saniye, Live stream minimum kalite vb.
        
        Returns:
            bool: Doğrulama başarılı ise True
        """
        pass
    
    @abstractmethod
    def calculate_engagement_score(self) -> float:
        """
        Videonun etkileşim skorunu hesaplar.
        
        Her video türü farklı kriterlere göre puan alabilir:
        - Standard: Görüntülenme, beğeni, yorum
        - Live: Canlı izleyici sayısı, süper chat
        - Short: Hızlı etkileşim, paylaşım
        
        Returns:
            float: 0.0 - 100.0 arası etkileşim skoru
        """
        pass
    
    @abstractmethod
    def get_recommended_duration_range(self) -> tuple[int, int]:
        """
        Video türüne göre önerilen süre aralığını döndürür.
        
        Örneğin:
        - Short videolar: (15, 60) saniye
        - Standard videolar: (60, 3600) saniye
        - Live stream: (300, 14400) saniye
        
        Returns:
            tuple[int, int]: (min_seconds, max_seconds)
        """
        pass
    
    # =============================================================================
    # CONCRETE METOTLAR - Tüm alt sınıflar için ortak davranışlar
    # =============================================================================
    
    def publish(self) -> bool:
        """
        Videoyu yayınlar.
        
        Returns:
            bool: İşlem başarılı ise True
        """
        if self._status == VideoStatus.DELETED:
            raise ValueError("Silinmiş video yayınlanamaz")
        
        if self._status == VideoStatus.FAILED:
            raise ValueError("Başarısız video yayınlanamaz")
        
        self._status = VideoStatus.PUBLISHED
        self._published_at = datetime.now()
        self._updated_at = datetime.now()
        
        # Public değilse, yayınlandığında public yap
        if self._visibility == VideoVisibility.PRIVATE:
            self._visibility = VideoVisibility.PUBLIC
        
        return True
    
    def block(self, reason: str = "") -> bool:
        """
        Videoyu engeller.
        
        Args:
            reason: Engelleme nedeni
        
        Returns:
            bool: İşlem başarılı ise True
        """
        self._status = VideoStatus.BLOCKED
        self._updated_at = datetime.now()
        print(f"Video engellendi. Sebep: {reason}")
        return True
    
    def delete(self) -> bool:
        """
        Videoyu siler (soft delete).
        
        Returns:
            bool: İşlem başarılı ise True
        """
        self._status = VideoStatus.DELETED
        self._visibility = VideoVisibility.PRIVATE
        self._updated_at = datetime.now()
        return True
    
    def add_view(self, count: int = 1) -> int:
        """
        Görüntülenme sayısını artırır.
        
        Args:
            count: Eklenecek görüntülenme sayısı
        
        Returns:
            int: Güncel görüntülenme sayısı
        """
        if count < 0:
            raise ValueError("Görüntülenme sayısı negatif olamaz")
        
        self._view_count += count
        self._updated_at = datetime.now()
        return self._view_count
    
    def add_like(self, count: int= 1) -> int:
        """
        Beğeni sayısını artırır.
        
        Args:
            count: Eklenecek beğeni sayısı
        
        Returns:
            int: Güncel beğeni sayısı
        """
        if count < 0:
            raise ValueError("Beğeni sayısı negatif olamaz")
        
        self._like_count += count
        self._updated_at = datetime.now()
        return self._like_count
    
    def add_dislike(self, count: int = 1) -> int:
        """
        Beğenmeme sayısını artırır.
        
        Args:
            count: Eklenecek beğenmeme sayısı
        
        Returns:
            int: Güncel beğenmeme sayısı
        """
        if count < 0:
            raise ValueError("Beğenmeme sayısı negatif olamaz")
        
        self._dislike_count += count
        self._updated_at = datetime.now()
        return self._dislike_count
    
    def add_comment(self, count: int = 1) -> int:
        """
        Yorum sayısını artırır.
        
        Args:
            count: Eklenecek yorum sayısı
        
        Returns:
            int: Güncel yorum sayısı
        """
        if count < 0:
            raise ValueError("Yorum sayısı negatif olamaz")
        
        self._comment_count += count
        self._updated_at = datetime.now()
        return self._comment_count
    
    def add_tag(self, tag: str) -> bool:
        """
        Video etiketi ekler.
        
        Args:
            tag: Eklenecek etiket
        
        Returns:
            bool: İşlem başarılı ise True
        """
        if not tag or len(tag.strip()) == 0:
            raise ValueError("Etiket boş olamaz")
        
        tag_clean = tag.strip().lower()
        
        if tag_clean not in self._tags:
            self._tags.append(tag_clean)
            self._updated_at = datetime.now()
            return True
        
        return False
    
    def remove_tag(self, tag: str) -> bool:
        """
        Video etiketini kaldırır.
        
        Args:
            tag: Kaldırılacak etiket
        
        Returns:
            bool: İşlem başarılı ise True
        """
        tag_clean = tag.strip().lower()
        
        if tag_clean in self._tags:
            self._tags.remove(tag_clean)
            self._updated_at = datetime.now()
            return True
        
        return False
    
    def get_like_ratio(self) -> float:
        """
        Beğeni oranını hesaplar.
        
        Returns:
            float: Beğeni oranı (0.0 - 100.0)
        """
        total_reactions = self._like_count + self._dislike_count
        if total_reactions == 0:
            return 0.0
        
        return (self._like_count / total_reactions) * 100
    
    def get_engagement_rate(self) -> float:
        """
        Temel etkileşim oranını hesaplar.
        
        Returns:
            float: Etkileşim oranı (yüzde)
        """
        if self._view_count == 0:
            return 0.0
        
        interactions = self._like_count + self._dislike_count + self._comment_count
        return (interactions / self._view_count) * 100
    
    def is_trending(self) -> bool:
        """
        Videonun trend olup olmadığını kontrol eder.
        
        Kriterler:
        - Son 24 saatte yayınlandı
        - En az 10,000 görüntülenme
        - En az %5 etkileşim oranı
        
        Returns:
            bool: Trend ise True
        """
        if not self._published_at:
            return False
        
        time_since_publish = datetime.now() - self._published_at
        if time_since_publish.total_seconds() > 86400:  # 24 saat
            return False
        
        if self._view_count < 10000:
            return False
        
        if self.get_engagement_rate() < 5.0:
            return False
        
        return True
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Video bilgilerini dictionary formatında döndürür.
        
        Returns:
            Dict[str, Any]: Video bilgileri
        """
        return {
            'video_id': self._video_id,
            'channel_id': self._channel_id,
            'title': self._title,
            'description': self._description,
            'duration_seconds': self._duration_seconds,
            'duration_formatted': self.duration_formatted,
            'visibility': self._visibility.value,
            'status': self._status.value,
            'category': self._category,
            'language': self._language,
            'view_count': self._view_count,
            'like_count': self._like_count,
            'dislike_count': self._dislike_count,
            'comment_count': self._comment_count,
            'like_ratio': round(self.get_like_ratio(), 2),
            'engagement_rate': round(self.get_engagement_rate(), 2),
            'tags': self._tags,
            'max_quality': self._max_quality.value,
            'is_monetized': self._is_monetized,
            'created_at': self._created_at.isoformat(),
            'updated_at': self._updated_at.isoformat(),
            'published_at': self._published_at.isoformat() if self._published_at else None,
            'thumbnail_url': self._thumbnail_url
        }
    
    def __repr__(self) -> str:
        """String reprezentasyonu"""
        return (
            f"<{self.__class__.__name__}("
            f"id={self._video_id}, "
            f"title={self._title[:30]}..., "
            f"duration={self.duration_formatted}, "
            f"views={self._view_count}, "
            f"status={self._status.value}"
            f")>"
        )
    
    def __str__(self) -> str:
        """Kullanıcı dostu string reprezentasyonu"""
        return f"{self._title} ({self.duration_formatted}) - {self._view_count:,} görüntülenme"
    
    # =============================================================================
    # CLASS METOTLAR
    # =============================================================================
    
    @classmethod
    def get_available_visibilities(cls) -> List[str]:
        """
        Mevcut tüm görünürlük durumlarını döndürür.
        
        Returns:
            List[str]: Görünürlük listesi
        """
        return [vis.value for vis in VideoVisibility]
    
    @classmethod
    def get_available_statuses(cls) -> List[str]:
        """
        Mevcut tüm video durumlarını döndürür.
        
        Returns:
            List[str]: Durum listesi
        """
        return [status.value for status in VideoStatus]
    
    @classmethod
    def get_available_qualities(cls) -> List[str]:
        """
        Mevcut tüm kalite seviyelerini döndürür.
        
        Returns:
            List[str]: Kalite listesi
        """
        return [quality.value for quality in VideoQuality]
    
    # =============================================================================
    # STATIC METOTLAR
    # =============================================================================
    
    @staticmethod
    def validate_video_title(title: str) -> bool:
        """
        Video başlığının geçerliliğini kontrol eder.
        
        Args:
            title: Kontrol edilecek başlık
        
        Returns:
            bool: Geçerli ise True
        """
        if not title or len(title.strip()) == 0:
            return False
        if len(title) > 200:
            return False
        # Uygunsuz karakterler kontrolü
        forbidden_chars = ['<', '>', '{', '}']
        return not any(char in title for char in forbidden_chars)
    
    @staticmethod
    def format_duration(seconds: int) -> str:
        """
        Saniyeyi formatlanmış süreye çevirir.
        
        Args:
            seconds: Saniye cinsinden süre
        
        Returns:
            str: Formatlanmış süre (HH:MM:SS veya MM:SS)
        """
        if seconds < 0:
            return "00:00"
        
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes:02d}:{secs:02d}"
    
    @staticmethod
    def generate_video_url(video_id: str) -> str:
        """
        Video URL'i oluşturur.
        
        Args:
            video_id: Video ID'si
        
        Returns:
            str: Oluşturulan URL
        """
        return f"https://smartvideoplatform.com/watch?v={video_id}"
    
    @staticmethod
    def estimate_file_size(duration_seconds: int, quality: VideoQuality) -> float:
        """
        Video dosya boyutunu tahmin eder (MB).
        
        Args:
            duration_seconds: Video süresi
            quality: Video kalitesi
        
        Returns:
            float: Tahmini dosya boyutu (MB)
        """
        # Kaliteye göre MB/dakika değerleri (yaklaşık bitrate bazlı)
        quality_rates = {
            VideoQuality.SD_360P: 2.0,
            VideoQuality.SD_480P: 3.5,
            VideoQuality.HD_720P: 7.0,
            VideoQuality.FULL_HD_1080P: 12.0,
            VideoQuality.QHD_1440P: 24.0,
            VideoQuality.UHD_4K: 45.0,
            VideoQuality.UHD_8K: 100.0
        }
        
        mb_per_minute = quality_rates.get(quality, 7.0)
        duration_minutes = duration_seconds / 60
        
        return duration_minutes * mb_per_minute
