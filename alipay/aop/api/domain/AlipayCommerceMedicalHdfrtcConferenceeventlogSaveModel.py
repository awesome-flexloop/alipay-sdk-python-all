#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcConferenceeventlogSaveModel(AlipayModel):
    content: Optional[str] = None
    device_info: Optional[str] = None
    event_type: Optional[str] = None
    user_id: Optional[str] = None
    user_type: Optional[str] = None
    video_conference_id: Optional[str] = None
