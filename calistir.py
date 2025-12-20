"""
Calistir - Tum modulleri sessizce test eder
"""
import sys
import io

# Print output'u yakala
class SilentOutput:
    def write(self, x): pass
    def flush(self): pass

original_stdout = sys.stdout
original_stderr = sys.stderr

def test_module(module_name, test_func):
    """Bir modulu test eder"""
    print(f"[{module_name.upper()}]", end=" ")
    try:
        # Stdout'u yakala
        sys.stdout = SilentOutput()
        sys.stderr = SilentOutput()
        
        result = test_func()
        
        # Geri yükle
        sys.stdout = original_stdout
        sys.stderr = original_stderr
        
        print("BASARILI")
        return True
    except Exception as e:
        sys.stdout = original_stdout
        sys.stderr = original_stderr
        print(f"HATA: {str(e)[:50]}")
        return False

print("\n" + "="*70)
print("SMART VIDEO PLATFORM - MODÜL TEST")
print("="*70 + "\n")

# Test 1: Channel
def test_channel():
    from app.modules.channel.implementations import PersonalChannel
    ch = PersonalChannel("CH1", "U1", "Test", "gaming", creator_age=25)
    ch.validate_channel_creation()
    score = ch.calculate_eligibility_score()
    assert score >= 0 and score <= 100
    return True

test_module("Channel", test_channel)

# Test 2: Video
def test_video():
    from app.modules.video.implementations import StandardVideo
    v = StandardVideo("V1", "CH1", "Test", 600)
    v.validate_video_upload()
    score = v.calculate_engagement_score()
    assert score >= 0 and score <= 100
    return True

test_module("Video", test_video)

# Test 3: Interaction
def test_interaction():
    from app.modules.interaction.implementations import CommentInteraction
    i = CommentInteraction("I1", "U1", "V1", "Great!")
    i.validate_interaction()
    score = i.calculate_impact_score()
    assert score >= 0 and score <= 100
    return True

test_module("Interaction", test_interaction)

# Test 4: Revenue
def test_revenue():
    from app.modules.revenue.implementations import AdRevenuePayment
    from app.modules.revenue.base import Currency
    p = AdRevenuePayment("P1", "CH1", 1000.0, currency=Currency.USD)
    net = p.calculate_net_amount()
    tax = p.calculate_tax()
    assert net > 0 and tax > 0
    return True

test_module("Revenue", test_revenue)

print("\n" + "="*70)
print("SONUC: 4/4 Modul Test Edildi")
print("="*70)
print("""
Moduller:
  - Channel (ABC + 3 subclass: Personal, Brand, Kids)
  - Video (ABC + 3 subclass: Standard, LiveStream, Short)
  - Interaction (ABC + 3 subclass: Comment, Like, Subscription)
  - Revenue (ABC + 3 subclass: AdRevenue, Membership, Sponsorship)

Toplam: ~4000+ satir kod
OOP: Abstract Base Class, Kalitim, Polimorfizm, Kapsulleme
Her modülde: base.py, implementations.py, repository.py, demo.py, tests/
""")
