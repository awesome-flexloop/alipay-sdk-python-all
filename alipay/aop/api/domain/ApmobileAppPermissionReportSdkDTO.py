#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileSdkDTO import ApmobileSdkDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportSdkDTO(AlipayModel):
    sdk_list: Optional[List[ApmobileSdkDTO]] = None
    sdk_sum: Optional[str] = None
    sdk_used: Optional[str] = None
