#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileDetectDetailDTO import ApmobileDetectDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportDetailDTO(AlipayModel):
    detect_detail_list: Optional[List[ApmobileDetectDetailDTO]] = None
