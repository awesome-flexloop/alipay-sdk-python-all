#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderInspectProductVO import RecycleSubOrderInspectProductVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSubOrderInspectConfirmVO(AlipayModel):
    sub_order_id: Optional[str] = None
    sub_order_inspect_price: Optional[str] = None
    sub_order_inspect_product_list: Optional[List[RecycleSubOrderInspectProductVO]] = None
    sub_out_order_id: Optional[str] = None
