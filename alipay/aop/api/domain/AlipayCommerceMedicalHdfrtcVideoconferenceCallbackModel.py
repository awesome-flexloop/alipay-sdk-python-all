#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcVideoconferenceCallbackModel(AlipayModel):
    event_data: Optional[str] = None
    event_id: Optional[str] = None
    event_type: Optional[str] = None
    notify_time: Optional[str] = None
