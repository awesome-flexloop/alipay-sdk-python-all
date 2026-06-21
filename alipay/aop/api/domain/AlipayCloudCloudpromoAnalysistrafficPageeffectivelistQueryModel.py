#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysistrafficPageeffectivelistQueryModel(AlipayModel):
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    page_name: Optional[str] = None
    page_url_md5: Optional[str] = None
    trend: Optional[str] = None
