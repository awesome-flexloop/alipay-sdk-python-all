#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisTrafficPageAliasDTO import OpenApiOperationAnalysisTrafficPageAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisTrafficPageResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisTrafficPageAliasDTO]] = None
