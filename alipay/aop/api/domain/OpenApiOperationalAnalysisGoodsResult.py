#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisGoodsAliasDTO import OpenApiOperationAnalysisGoodsAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisGoodsResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisGoodsAliasDTO]] = None
