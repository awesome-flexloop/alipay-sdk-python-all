#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisGoodsRankAliasDTO import OpenApiOperationAnalysisGoodsRankAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisGoodsRankResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisGoodsRankAliasDTO]] = None
