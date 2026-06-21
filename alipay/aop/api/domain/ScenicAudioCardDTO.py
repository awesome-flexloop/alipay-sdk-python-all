#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicAudioCardDTO(AlipayModel):
    audio_url: Optional[str] = None
    img_url: Optional[str] = None
    row_type: Optional[str] = None
    tags: Optional[str] = None
    text: Optional[str] = None
    title: Optional[str] = None
