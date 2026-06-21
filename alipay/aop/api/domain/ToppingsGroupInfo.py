#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupRestrictionInfo import GroupRestrictionInfo
from alipay.aop.api.domain.ToppingsInfo import ToppingsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ToppingsGroupInfo(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    optional_toppings: Optional[List[ToppingsInfo]] = None
    restriction_info: Optional[GroupRestrictionInfo] = None
