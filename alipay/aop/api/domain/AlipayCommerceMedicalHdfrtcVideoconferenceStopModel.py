#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcVideoconferenceStopModel(AlipayModel):
    device_model: Optional[str] = None
    device_source: Optional[str] = None
    end_type: Optional[str] = None
    role: Optional[str] = None
    source_type: Optional[str] = None
    space_id: Optional[str] = None
    user_id: Optional[str] = None
    video_conference_id: Optional[str] = None
