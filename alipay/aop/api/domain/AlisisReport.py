#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportCondition import ReportCondition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlisisReport(AlipayModel):
    conditions: Optional[List[ReportCondition]] = None
    report_desc: Optional[str] = None
    report_name: Optional[str] = None
    report_uk: Optional[str] = None
