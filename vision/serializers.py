from rest_framework import serializers
from .models import RasmYuklash
from .models import RasmYuklash, LivenessTest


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