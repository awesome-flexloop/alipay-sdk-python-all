#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisCategoryDetailAliasDTO import OpenApiOperationAnalysisCategoryDetailAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisCategoryDetailResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisCategoryDetailAliasDTO]] = None
