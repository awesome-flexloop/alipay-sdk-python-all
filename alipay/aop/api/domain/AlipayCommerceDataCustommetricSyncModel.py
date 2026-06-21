#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CustomMetric import CustomMetric
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataCustommetricSyncModel(AlipayModel):
    metric_data: Optional[List[CustomMetric]] = None
    namespace: Optional[str] = None
