#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataItem(AlipayModel):
    biz_trace_id: Optional[str] = None
    ext_res_field: Optional[str] = None
    highlight_summary: Optional[str] = None
    highlight_title: Optional[str] = None
    id: Optional[str] = None
    images: Optional[str] = None
    item_total_count: Optional[str] = None
    score: Optional[str] = None
    sequence: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
    trace_id: Optional[str] = None
