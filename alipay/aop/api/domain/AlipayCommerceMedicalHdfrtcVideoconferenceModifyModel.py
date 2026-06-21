#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcVideoconferenceModifyModel(AlipayModel):
    real_end_time: Optional[str] = None
    source_type: Optional[str] = None
    status: Optional[str] = None
    video_conference_id: Optional[str] = None
