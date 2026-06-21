#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AwardedEquityVO(AlipayModel):
    budget_type: Optional[str] = None
    camp_id: Optional[str] = None
    camp_order_id: Optional[str] = None
    channel: Optional[str] = None
    display_info: Optional[str] = None
    exists_equity: Optional[str] = None
    interest_id: Optional[str] = None
    prize_amount: Optional[str] = None
    prize_biz_type: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_strategy_type: Optional[str] = None
    send_order_id: Optional[str] = None
    voucher_gmt_create: Optional[str] = None
    voucher_gmt_expired: Optional[str] = None
    voucher_gmt_modified: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_status: Optional[str] = None
    voucher_template_id: Optional[str] = None
