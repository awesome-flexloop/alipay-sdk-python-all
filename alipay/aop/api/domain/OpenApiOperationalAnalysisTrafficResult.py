#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisTrafficAliasDTO import OpenApiOperationAnalysisTrafficAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisTrafficResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisTrafficAliasDTO]] = None
