#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NormalBusinessTimeRule import NormalBusinessTimeRule
from alipay.aop.api.domain.PreOrderConfigInfo import PreOrderConfigInfo
from alipay.aop.api.domain.SpecialBusinessTimeRule import SpecialBusinessTimeRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopOrderConfigInfo(AlipayModel):
    ext_infos: Optional[str] = None
    order_entry_status: Optional[str] = None
    order_normal_business_time: Optional[List[NormalBusinessTimeRule]] = None
    order_special_business_time: Optional[List[SpecialBusinessTimeRule]] = None
    order_status: Optional[str] = None
    pre_order_config: Optional[PreOrderConfigInfo] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
