#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AdressInfo import AdressInfo
from alipay.aop.api.domain.ConditionInfo import ConditionInfo
from alipay.aop.api.domain.FenceInfo import FenceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcShopgroupCreateModel(AlipayModel):
    address_info: Optional[AdressInfo] = None
    condition_list: Optional[List[ConditionInfo]] = None
    enterprise_id: Optional[str] = None
    fence_info: Optional[FenceInfo] = None
    shop_group_name: Optional[str] = None
    shop_type: Optional[str] = None
