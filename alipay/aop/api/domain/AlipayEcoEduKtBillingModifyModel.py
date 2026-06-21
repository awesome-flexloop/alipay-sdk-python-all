#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtBillingModifyModel(AlipayModel):
    bank_success: Optional[str] = None
    buyer_logon_id: Optional[str] = None
    buyer_user_id: Optional[str] = None
    buyer_user_open_id: Optional[str] = None
    fund_change: Optional[str] = None
    gmt_refund: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_detail_item_list: Optional[str] = None
    refund_reason: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
