#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductUsageInfo import ProductUsageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkspaceResourceUsage(AlipayModel):
    end_time: Optional[str] = None
    product_usage_infos: Optional[List[ProductUsageInfo]] = None
    start_time: Optional[str] = None
