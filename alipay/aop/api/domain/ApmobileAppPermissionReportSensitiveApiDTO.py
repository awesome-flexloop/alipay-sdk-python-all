#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileAppApiUsedOverviewDTO import ApmobileAppApiUsedOverviewDTO
from alipay.aop.api.domain.ApmobileUseApiDTO import ApmobileUseApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportSensitiveApiDTO(AlipayModel):
    api_used_list: Optional[List[ApmobileUseApiDTO]] = None
    api_used_overview_list: Optional[List[ApmobileAppApiUsedOverviewDTO]] = None
    api_used_total: Optional[str] = None
