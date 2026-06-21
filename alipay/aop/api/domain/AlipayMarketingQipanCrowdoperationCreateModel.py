#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenCrowdOperationPoolRequest import OpenCrowdOperationPoolRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingQipanCrowdoperationCreateModel(AlipayModel):
    crowd_name: Optional[str] = None
    operation_pool_list: Optional[List[OpenCrowdOperationPoolRequest]] = None
