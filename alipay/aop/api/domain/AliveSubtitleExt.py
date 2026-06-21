#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AliveSubtitleExt(AlipayModel):
    action_type: Optional[str] = None
    action_url: Optional[str] = None
    confidence: Optional[str] = None
    end_time: Optional[str] = None
    index: Optional[str] = None
    info_sec_result: Optional[str] = None
    start_time: Optional[str] = None
    sub_index: Optional[str] = None
