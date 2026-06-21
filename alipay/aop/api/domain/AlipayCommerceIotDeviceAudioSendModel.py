#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceAudioSendModel(AlipayModel):
    audio_id: Optional[str] = None
    audio_rule: Optional[str] = None
    biz_tid: Optional[str] = None
    play_type: Optional[str] = None
