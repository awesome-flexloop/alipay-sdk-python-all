#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysiscommodityCommodityrankingQueryModel(AlipayModel):
    cate_id: Optional[str] = None
    cate_name: Optional[str] = None
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    indicator_top: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
    trend: Optional[str] = None
