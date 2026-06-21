#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CdpDisplayContent(AlipayModel):
    action_url: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    image_url: Optional[str] = None
    text: Optional[str] = None
    type: Optional[str] = None
