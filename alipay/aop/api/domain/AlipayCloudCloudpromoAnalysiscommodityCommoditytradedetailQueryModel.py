#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAnalysisCommonRequest import OpenApiAnalysisCommonRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAnalysiscommodityCommoditytradedetailQueryModel(AlipayModel):
    common_request: Optional[OpenApiAnalysisCommonRequest] = None
    spu_cat_name: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
