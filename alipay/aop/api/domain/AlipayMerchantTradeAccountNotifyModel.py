#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayType import PayType
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantTradeAccountNotifyModel(AlipayModel):
    cashier_id: Optional[str] = None
    isv_app_id: Optional[str] = None
    merchant_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    payer_bank_type_list: Optional[List[PayType]] = None
    payer_total_amount: Optional[str] = None
    payer_total_count: Optional[str] = None
    payer_user_no: Optional[str] = None
    payer_user_type: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    sub_trade_channel: Optional[str] = None
    third_party_merchant_no: Optional[str] = None
    third_party_trade_no: Optional[str] = None
    total_amount: Optional[str] = None
    total_count: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_channel: Optional[str] = None
    trade_time: Optional[str] = None
