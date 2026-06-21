#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AosHotItem(AlipayModel):
    biz_trace_id: Optional[str] = None
    image: Optional[str] = None
    score: Optional[str] = None
    sequence: Optional[str] = None
    title: Optional[str] = None
    trace_id: Optional[str] = None
