#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysisoverviewPidtrendQueryModel(AlipayModel):
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    merchant_id: Optional[str] = None
