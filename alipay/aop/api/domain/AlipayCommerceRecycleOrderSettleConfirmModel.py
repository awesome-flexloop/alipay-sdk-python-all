#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderSettleConfirmVO import RecycleSubOrderSettleConfirmVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderSettleConfirmModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    sub_order_settle_confirm_list: Optional[List[RecycleSubOrderSettleConfirmVO]] = None
    user_id: Optional[str] = None
