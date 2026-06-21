#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectAccountNotifyModel(AlipayModel):
    amount: Optional[str] = None
    mrchind_app_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_merchant_no: Optional[str] = None
    pay_channel: Optional[str] = None
    payer_bank_type: Optional[str] = None
    payer_total_amount_on_the_merchant: Optional[str] = None
    payer_total_count_on_the_merchant: Optional[str] = None
    payer_user_no: Optional[str] = None
    shop_code: Optional[str] = None
    shop_name: Optional[str] = None
    smid: Optional[str] = None
    third_party_merchant_no: Optional[str] = None
    third_party_trade_no: Optional[str] = None
    total_amount: Optional[str] = None
    total_count: Optional[str] = None
    trade_time: Optional[str] = None
