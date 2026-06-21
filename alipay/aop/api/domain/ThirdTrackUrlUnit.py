#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ThirdTrackUrlUnit(AlipayModel):
    biz_type: Optional[str] = None
    report_type: Optional[str] = None
    track_type: Optional[str] = None
    track_url: Optional[str] = None
