"""
Video Yönetim Modülü - Repository Katmanı

Bu dosya, video verilerinin saklanması ve yönetimi için repository pattern uygular.
In-memory veri saklama kullanır.
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from .base import VideoBase, VideoVisibility, VideoStatus


class VideoRepository:
    """
    Video verilerini yöneten repository sınıfı.
    
    In-memory storage kullanarak CRUD operasyonlarını sağlar.
    """
    
    def __init__(self):
        """VideoRepository constructor"""
        self._videos: Dict[str, VideoBase] = {}
        self._operation_count = 0
    
    def save(self, video: VideoBase) -> bool:
        """Video kaydeder"""
        if not video:
            raise ValueError("Video nesnesi None olamaz")
        
        self._videos[video.video_id] = video
        self._operation_count += 1
        return True
    
    def find_by_id(self, video_id: str) -> Optional[VideoBase]:
        """ID'ye göre video bulur"""
        return self._videos.get(video_id)
    
    def find_all(self) -> List[VideoBase]:
        """Tüm videoları döndürür"""
        return list(self._videos.values())
    
    def update(self, video: VideoBase) -> bool:
        """Videoyu günceller"""
        if video.video_id not in self._videos:
            raise ValueError(f"Video bulunamadı: {video.video_id}")
        return self.save(video)
    
    def delete(self, video_id: str) -> bool:
        """Videoyu siler"""
        if video_id not in self._videos:
            return False
        del self._videos[video_id]
        self._operation_count += 1
        return True
    
    def find_by_channel(self, channel_id: str) -> List[VideoBase]:
        """Kanala göre videoları filtreler"""
        return [v for v in self._videos.values() if v.channel_id == channel_id]
    
    def find_by_status(self, status: VideoStatus) -> List[VideoBase]:
        """Duruma göre videoları filtreler"""
        return [v for v in self._videos.values() if v.status == status]
    
    def find_by_visibility(self, visibility: VideoVisibility) -> List[VideoBase]:
        """Görünürlüğe göre videoları filtreler"""
        return [v for v in self._videos.values() if v.visibility == visibility]
    
    def find_by_view_range(self, min_views: int, max_views: Optional[int] = None) -> List[VideoBase]:
        """Görüntülenme aralığına göre filtreler"""
        if max_views is None:
            return [v for v in self._videos.values() if v.view_count >= min_views]
        return [v for v in self._videos.values() if min_views <= v.view_count <= max_views]
    
    def get_top_videos_by_views(self, limit: int = 10) -> List[VideoBase]:
        """En çok izlenen videoları döndürür"""
        videos = list(self._videos.values())
        videos.sort(key=lambda v: v.view_count, reverse=True)
        return videos[:limit]
    
    def get_trending_videos(self) -> List[VideoBase]:
        """Trend videoları döndürür"""
        return [v for v in self._videos.values() if v.is_trending()]
    
    def get_statistics(self) -> Dict[str, Any]:
        """Repository istatistiklerini döndürür"""
        videos = list(self._videos.values())
        if not videos:
            return {'total_videos': 0, 'message': 'Henüz video yok'}
        
        total_views = sum(v.view_count for v in videos)
        total_likes = sum(v.like_count for v in videos)
        
        return {
            'total_videos': len(videos),
            'total_views': total_views,
            'total_likes': total_likes,
            'average_views_per_video': total_views // len(videos) if videos else 0,
            'operation_count': self._operation_count
        }
    
    def count(self) -> int:
        """Toplam video sayısı"""
        return len(self._videos)
    
    def clear_all(self) -> bool:
        """Tüm videoları siler"""
        self._videos.clear()
        self._operation_count += 1
        return True
    
    @classmethod
    def create_in_memory_repository(cls) -> 'VideoRepository':
        """In-memory repository oluşturur"""
        return cls()
    
    def __len__(self) -> int:
        return len(self._videos)
    
    def __contains__(self, video_id: str) -> bool:
        return video_id in self._videos
