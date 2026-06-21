#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LiveContentInfo import LiveContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveInfo(AlipayModel):
    content_info_list: Optional[List[LiveContentInfo]] = None
    live_end_time: Optional[str] = None
    live_id: Optional[str] = None
    live_start_time: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
