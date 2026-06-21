#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportData import ReportData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceOrderreportCreateModel(AlipayModel):
    biz_token: Optional[str] = None
    data: Optional[List[ReportData]] = None
    order_outer_id: Optional[str] = None
    report_date: Optional[str] = None
