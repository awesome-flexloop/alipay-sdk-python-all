#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysistrafficSourceanalysisQueryModel(AlipayModel):
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    first_source_type: Optional[str] = None
    second_source_type: Optional[str] = None
    trend: Optional[str] = None
