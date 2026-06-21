#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysisoverviewApplistQueryModel(AlipayModel):
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    hit_app_id: Optional[str] = None
    merchant_id: Optional[str] = None
