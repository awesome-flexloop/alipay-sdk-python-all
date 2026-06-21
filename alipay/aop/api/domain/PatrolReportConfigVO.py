#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportConfig import ReportConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PatrolReportConfigVO(AlipayModel):
    report_config: Optional[List[ReportConfig]] = None
    report_switch: Optional[str] = None
