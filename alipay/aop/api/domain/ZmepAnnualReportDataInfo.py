#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepAnnualReportInfo import ZmepAnnualReportInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAnnualReportDataInfo(AlipayModel):
    hits: Optional[List[ZmepAnnualReportInfo]] = None
    total: Optional[str] = None
