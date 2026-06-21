#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdOperationNodeOptionDetail import CrowdOperationNodeOptionDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdOperationNodeOption(AlipayModel):
    code: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    option_id_list: Optional[str] = None
    option_list: Optional[List[CrowdOperationNodeOptionDetail]] = None
    option_text_list: Optional[str] = None
    option_value_list: Optional[str] = None
