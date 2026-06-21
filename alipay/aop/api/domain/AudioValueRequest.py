#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AudioValueRequest(AlipayModel):
    audio_id: Optional[str] = None
    audio_name: Optional[str] = None
    audio_size: Optional[str] = None
    audio_type: Optional[str] = None
