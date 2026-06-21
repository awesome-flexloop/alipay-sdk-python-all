#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReportData(AlipayModel):
    city_code: Optional[str] = None
    line_code: Optional[str] = None
    position_id: Optional[str] = None
    pv: Optional[str] = None
    uv: Optional[str] = None
