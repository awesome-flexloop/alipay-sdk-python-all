#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VideoValueRequest(AlipayModel):
    video_id: Optional[str] = None
    video_name: Optional[str] = None
    video_size: Optional[str] = None
    video_type: Optional[str] = None
