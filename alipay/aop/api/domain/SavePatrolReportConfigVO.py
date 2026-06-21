#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportConfigVO import ReportConfigVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SavePatrolReportConfigVO(AlipayModel):
    report_config: Optional[List[ReportConfigVO]] = None
    report_switch: Optional[str] = None
