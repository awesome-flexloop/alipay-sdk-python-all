#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FeeItemInfo import FeeItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductUsageInfo(AlipayModel):
    display_name: Optional[str] = None
    fee_item_infos: Optional[List[FeeItemInfo]] = None
    icon: Optional[str] = None
    name: Optional[str] = None
