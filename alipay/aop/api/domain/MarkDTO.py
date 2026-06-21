#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarkDTO(AlipayModel):
    pic_urls: Optional[str] = None
    video_card_vo: Optional[str] = None
