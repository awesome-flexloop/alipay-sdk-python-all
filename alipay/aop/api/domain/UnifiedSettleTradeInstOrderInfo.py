#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnifiedSettleTradeInstOrderInfo(AlipayModel):
    amount: Optional[str] = None
    biz_memo: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inst_serial_no: Optional[str] = None
    order_id: Optional[str] = None
    payer_card_name: Optional[str] = None
    payer_card_no: Optional[str] = None
    payer_inst_id: Optional[str] = None
    status: Optional[str] = None
