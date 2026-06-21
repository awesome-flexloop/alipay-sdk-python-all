#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FloorVideo(AlipayModel):
    floor_id: Optional[str] = None
    if_changed: Optional[str] = None
    video_urls: Optional[str] = None
