#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppVisitTrendDataResponse(AlipayModel):
    app_pv: Optional[str] = None
    app_uv: Optional[str] = None
    report_time: Optional[str] = None
