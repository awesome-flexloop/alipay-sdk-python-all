#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportResultInfo import ReportResultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthLaboratoryReport(AlipayModel):
    item_name: Optional[str] = None
    result_info_list: Optional[List[ReportResultInfo]] = None
