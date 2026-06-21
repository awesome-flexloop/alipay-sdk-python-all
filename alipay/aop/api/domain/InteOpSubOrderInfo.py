#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteOpShopInfoVO import InteOpShopInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpSubOrderInfo(AlipayModel):
    memo: Optional[str] = None
    shop_infos: Optional[List[InteOpShopInfoVO]] = None
    sub_order_no: Optional[str] = None
    sub_order_status: Optional[str] = None
    type: Optional[str] = None
