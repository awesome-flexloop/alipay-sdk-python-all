#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityVoiceprintPrecreateModel(AlipayModel):
    base_64_audio_data: Optional[str] = None
    device_id: Optional[str] = None
    device_name: Optional[str] = None
    register_info: Optional[str] = None
    register_token: Optional[str] = None
    voice_text: Optional[str] = None
