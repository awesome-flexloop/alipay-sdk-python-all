#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAgentVoiceUploadModel(AlipayModel):
    agent_voice_sid: Optional[str] = None
    agreement_no: Optional[str] = None
    base_64_audio_data: Optional[str] = None
    device_name: Optional[str] = None
    mode: Optional[str] = None
    scene: Optional[str] = None
    voice_data_type: Optional[str] = None
    voice_verify_step: Optional[str] = None
