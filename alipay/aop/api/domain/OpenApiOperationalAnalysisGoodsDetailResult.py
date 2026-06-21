#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisGoodsDetailAliasDTO import OpenApiOperationAnalysisGoodsDetailAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisGoodsDetailResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisGoodsDetailAliasDTO]] = None
