#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsEndorseItem import InsEndorseItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsScenePolicyEndorseApplyModel(AlipayModel):
    endorse_items: Optional[List[InsEndorseItem]] = None
    out_request_no: Optional[str] = None
    policy_no: Optional[str] = None
    source: Optional[str] = None
