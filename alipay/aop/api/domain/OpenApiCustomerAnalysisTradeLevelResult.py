#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisCustomerTrdLvlAliasDTO import OpenApiOperationAnalysisCustomerTrdLvlAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiCustomerAnalysisTradeLevelResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisCustomerTrdLvlAliasDTO]] = None
