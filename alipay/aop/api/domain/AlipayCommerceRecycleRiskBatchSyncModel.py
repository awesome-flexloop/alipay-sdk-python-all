#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleBlackList import RecycleBlackList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleRiskBatchSyncModel(AlipayModel):
    black_list: Optional[List[RecycleBlackList]] = None
    black_list_type: Optional[str] = None
    service_category_code: Optional[str] = None
