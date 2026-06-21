#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisCategoryRankAliasDTO import OpenApiOperationAnalysisCategoryRankAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisCategoryRankResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisCategoryRankAliasDTO]] = None
