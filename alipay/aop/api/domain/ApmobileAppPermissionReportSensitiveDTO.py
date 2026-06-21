#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileAppPermissionUsedDTO import ApmobileAppPermissionUsedDTO
from alipay.aop.api.domain.ApmobileAppPermissionUsedOverviewDTO import ApmobileAppPermissionUsedOverviewDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportSensitiveDTO(AlipayModel):
    permission_apply: Optional[str] = None
    permission_over_apply: Optional[str] = None
    permission_over_used: Optional[str] = None
    permission_sum: Optional[str] = None
    permission_used: Optional[str] = None
    permission_used_list: Optional[List[ApmobileAppPermissionUsedDTO]] = None
    permission_used_overview_list: Optional[List[ApmobileAppPermissionUsedOverviewDTO]] = None
