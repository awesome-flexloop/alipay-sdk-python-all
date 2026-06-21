#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenCrowdOperationNodeRequest import OpenCrowdOperationNodeRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCrowdOperationPoolRequest(AlipayModel):
    crowd_pool_type: Optional[str] = None
    in_operation_type: Optional[str] = None
    operation_node_list: Optional[List[OpenCrowdOperationNodeRequest]] = None
    out_operation_type: Optional[str] = None
