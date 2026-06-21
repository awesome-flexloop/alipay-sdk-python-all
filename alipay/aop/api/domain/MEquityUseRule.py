#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MItemInfo import MItemInfo
from alipay.aop.api.domain.MTimeControlInfo import MTimeControlInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MEquityUseRule(AlipayModel):
    disabled_times: Optional[List[MTimeControlInfo]] = None
    min_cost_amount: Optional[str] = None
    suit_item_list: Optional[List[MItemInfo]] = None
    usaged_times: Optional[List[MTimeControlInfo]] = None
