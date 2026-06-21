#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisCustomerAliasDTO import OpenApiOperationAnalysisCustomerAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiCustomerAnalysisResult(AlipayModel):
    all_user_data: Optional[List[OpenApiOperationAnalysisCustomerAliasDTO]] = None
    new_user_data: Optional[List[OpenApiOperationAnalysisCustomerAliasDTO]] = None
    old_user_data: Optional[List[OpenApiOperationAnalysisCustomerAliasDTO]] = None
