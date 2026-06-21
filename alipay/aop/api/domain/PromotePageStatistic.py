#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotePageStatistic(AlipayModel):
    conversion_cnt: Optional[str] = None
    page_id: Optional[str] = None
    page_name: Optional[str] = None
    pv: Optional[str] = None
    report_date: Optional[str] = None
    residence_time: Optional[str] = None
    uv: Optional[str] = None
