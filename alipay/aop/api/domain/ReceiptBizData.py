#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReceiptDiscountInfo import ReceiptDiscountInfo
from alipay.aop.api.domain.ReceiptSku import ReceiptSku
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptBizData(AlipayModel):
    actual_pay_amount: Optional[str] = None
    actual_pay_time: Optional[str] = None
    change_amount: Optional[str] = None
    currency: Optional[str] = None
    fetch_num: Optional[str] = None
    invoice_entry: Optional[str] = None
    merchant_discount_amount: Optional[str] = None
    merchant_name: Optional[str] = None
    origin_amount: Optional[str] = None
    other_discount_info: Optional[List[ReceiptDiscountInfo]] = None
    out_biz_id: Optional[str] = None
    out_trade_id: Optional[str] = None
    pay_status: Optional[str] = None
    platform_discount_amount: Optional[str] = None
    shop_address: Optional[str] = None
    shop_contract: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    skus: Optional[List[ReceiptSku]] = None
    trade_id: Optional[str] = None
    trade_source: Optional[str] = None
