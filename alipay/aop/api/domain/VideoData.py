#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VideoData(AlipayModel):
    duration: Optional[str] = None
    index: Optional[str] = None
    video_id: Optional[str] = None
    video_name: Optional[str] = None
    video_url: Optional[str] = None
