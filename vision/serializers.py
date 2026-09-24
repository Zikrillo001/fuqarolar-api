from rest_framework import serializers
from .models import RasmYuklash
from .models import RasmYuklash, LivenessTest, YuzSolishtirish


class YuzSolishtirishSerializer(serializers.ModelSerializer):

    natija_matn = serializers.CharField(
        source='get_natija_display',
        read_only=True
    )
    oxshashlik_foiz = serializers.SerializerMethodField()

    class Meta:
        model = YuzSolishtirish
        fields = [
            'id',
            'rasm_1',
            'rasm_2',
            'natija',
            'natija_matn',
            'oxshashlik',
            'oxshashlik_foiz',
            'masofa',
            'xato_xabar',
            'yaratilgan',
        ]
        read_only_fields = [
            'natija', 'natija_matn',
            'oxshashlik', 'oxshashlik_foiz',
            'masofa', 'xato_xabar', 'yaratilgan',
        ]

    def get_oxshashlik_foiz(self, obj):
        # 0.85 → "85.0%"
        return f"{obj.oxshashlik * 100:.1f}%"


class LivenessSerializer(serializers.ModelSerializer):

    class Meta:
        model = LivenessTest
        fields = [
            'id',
            'session_id',
            'rasm_1',
            'rasm_2',
            'rasm_3',
            'ear_1',
            'ear_2',
            'ear_3',
            'natija',
            'ishonch_darajasi',
            'xato_xabar',
            'yaratilgan',
        ]
        read_only_fields = [
            'ear_1', 'ear_2', 'ear_3',
            'natija', 'ishonch_darajasi',
            'xato_xabar', 'yaratilgan',
        ]


class RasmYuklashSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = RasmYuklash
        fields = [
            'id',
            'rasm',
            'yuzlar_soni',
            'natija_rasm',
            'holat',
            'xato_xabar',
            'yaratilgan',
        ]
        read_only_fields = [
            'yuzlar_soni',
            'natija_rasm',
            'holat',
            'xato_xabar',
            'yaratilgan',
        ]