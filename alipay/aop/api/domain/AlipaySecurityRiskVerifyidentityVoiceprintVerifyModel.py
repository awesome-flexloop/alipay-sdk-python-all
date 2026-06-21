#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityVoiceprintVerifyModel(AlipayModel):
    base_64_audio_data: Optional[str] = None
    device_id: Optional[str] = None
    device_name: Optional[str] = None
    flow_data: Optional[str] = None
    long_verify_session_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    scene_id: Optional[str] = None
    verify_session_id: Optional[str] = None
    voice_data_type: Optional[str] = None
    voice_verify_step: Optional[str] = None
