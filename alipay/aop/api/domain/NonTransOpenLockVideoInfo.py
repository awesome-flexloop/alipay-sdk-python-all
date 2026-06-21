#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NonTransOpenLockVideoInfo(AlipayModel):
    fail_reason: Optional[str] = None
    video_id: Optional[str] = None
    video_urls: Optional[str] = None
