#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnxinkaDeliverDetailResponse(AlipayModel):
    agent_commission: Optional[str] = None
    agent_name: Optional[str] = None
    card_no: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_id: Optional[str] = None
    refund_agent_commission: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_cash: Optional[str] = None
    refund_saas_commission: Optional[str] = None
    refund_time: Optional[str] = None
    saas_commission: Optional[str] = None
    saas_name: Optional[str] = None
    settle_batch_no: Optional[str] = None
    settle_pid: Optional[str] = None
    settle_shop_id: Optional[str] = None
    settle_shop_memo: Optional[str] = None
    settle_shop_name: Optional[str] = None
    third_settlement_amount: Optional[str] = None
    trade_no: Optional[str] = None
    use_amount: Optional[str] = None
    use_cash: Optional[str] = None
    use_status: Optional[str] = None
    use_time: Optional[str] = None
