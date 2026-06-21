#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationAnalysisTrafficSourceAliasDTO import OpenApiOperationAnalysisTrafficSourceAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisTrafficSourceResult(AlipayModel):
    items: Optional[List[OpenApiOperationAnalysisTrafficSourceAliasDTO]] = None
