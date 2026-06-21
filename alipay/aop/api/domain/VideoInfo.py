#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VideoInfo(AlipayModel):
    duration: Optional[str] = None
    first_frame_url: Optional[str] = None
    height: Optional[str] = None
    origin_url: Optional[str] = None
    oss_url: Optional[str] = None
    poster_url: Optional[str] = None
    signature: Optional[str] = None
    size: Optional[str] = None
    url: Optional[str] = None
    width: Optional[str] = None
