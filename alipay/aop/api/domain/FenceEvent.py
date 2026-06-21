#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AudioEvent import AudioEvent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FenceEvent(AlipayModel):
    audio_events: Optional[List[AudioEvent]] = None
    fence_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    multi_audio_interval: Optional[str] = None
    radius: Optional[str] = None
