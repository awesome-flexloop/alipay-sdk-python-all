#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AosGoodItem(AlipayModel):
    biz_trace_id: Optional[str] = None
    id: Optional[str] = None
    images: Optional[str] = None
    score: Optional[str] = None
    title: Optional[str] = None
    trace_id: Optional[str] = None
