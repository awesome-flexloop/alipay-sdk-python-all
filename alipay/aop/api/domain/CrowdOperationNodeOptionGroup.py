#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdOperationNodeOption import CrowdOperationNodeOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdOperationNodeOptionGroup(AlipayModel):
    code: Optional[str] = None
    node_option_list: Optional[List[CrowdOperationNodeOption]] = None
