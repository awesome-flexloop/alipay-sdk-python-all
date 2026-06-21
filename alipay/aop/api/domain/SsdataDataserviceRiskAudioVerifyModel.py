#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceRiskAudioVerifyModel(AlipayModel):
    audio_content: Optional[str] = None
    audio_type: Optional[str] = None
    checker: Optional[str] = None
    risk_type: Optional[str] = None
    sample_rate: Optional[str] = None
