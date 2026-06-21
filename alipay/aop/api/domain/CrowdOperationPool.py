#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdOperationNode import CrowdOperationNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdOperationPool(AlipayModel):
    crowd_pool_code: Optional[str] = None
    crowd_pool_type: Optional[str] = None
    in_operation_type: Optional[str] = None
    node_list: Optional[List[CrowdOperationNode]] = None
    out_operation_type: Optional[str] = None
