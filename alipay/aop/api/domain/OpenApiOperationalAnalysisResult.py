#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOperationOverviewAliasDTO import OpenApiOperationOverviewAliasDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationalAnalysisResult(AlipayModel):
    items: Optional[List[OpenApiOperationOverviewAliasDTO]] = None
