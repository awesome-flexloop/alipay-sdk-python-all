#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlmReportData import AlmReportData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceYuebaoassetDetailSendModel(AlipayModel):
    alm_report_data: Optional[List[AlmReportData]] = None
