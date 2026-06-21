#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryInvoiceDetail(AlipayModel):
    bill_amount: Optional[str] = None
    bill_type: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    biz_env_name: Optional[str] = None
    biz_mth: Optional[str] = None
    currency: Optional[str] = None
    discount_amount: Optional[str] = None
    fee_item_code: Optional[str] = None
    fee_item_name: Optional[str] = None
    nonpayment_amount: Optional[str] = None
    order_no: Optional[str] = None
    origin_bill_amount: Optional[str] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
    real_amount: Optional[str] = None
    spec_instance_id: Optional[str] = None
    walle_source_id: Optional[str] = None
    wallet_source: Optional[str] = None
