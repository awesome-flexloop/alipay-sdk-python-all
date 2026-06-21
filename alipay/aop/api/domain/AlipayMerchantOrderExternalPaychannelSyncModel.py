#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderExternalPaychannelSyncModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_status: Optional[str] = None
    buyer_pay_amount: Optional[str] = None
    discount_amount: Optional[str] = None
    fund_bill_list: Optional[str] = None
    gmt_payment: Optional[str] = None
    mdiscount_amount: Optional[str] = None
    notify_time: Optional[str] = None
    notify_type: Optional[str] = None
    origin_trade_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_channel: Optional[str] = None
    receipt_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_total_amount: Optional[str] = None
    total_amount: Optional[str] = None
