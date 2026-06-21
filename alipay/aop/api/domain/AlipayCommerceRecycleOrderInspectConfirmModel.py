#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderInspectConfirmVO import RecycleSubOrderInspectConfirmVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderInspectConfirmModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_inspect_price: Optional[str] = None
    out_order_id: Optional[str] = None
    sub_order_inspect_confirm_list: Optional[List[RecycleSubOrderInspectConfirmVO]] = None
    user_id: Optional[str] = None
