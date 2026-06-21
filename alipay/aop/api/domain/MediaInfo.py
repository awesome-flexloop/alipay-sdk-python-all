#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MediaInfo(AlipayModel):
    media_source: Optional[str] = None
    media_type: Optional[str] = None
    media_url: Optional[str] = None
