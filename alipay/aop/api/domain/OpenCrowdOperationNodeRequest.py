#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenCrowdOperationOptionRequest import OpenCrowdOperationOptionRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCrowdOperationNodeRequest(AlipayModel):
    node_code: Optional[str] = None
    node_type: Optional[str] = None
    operation_option_list: Optional[List[OpenCrowdOperationOptionRequest]] = None
