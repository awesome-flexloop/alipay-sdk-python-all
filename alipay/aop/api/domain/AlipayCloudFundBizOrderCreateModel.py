#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundBizOrderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_industry: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    ext_params: Optional[str] = None
    item_detail: Optional[str] = None
    logistic_status: Optional[str] = None
    order_created_time: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_status: Optional[str] = None
    real_amount: Optional[str] = None
    seller_id: Optional[str] = None
    seller_open_id: Optional[str] = None
    service_type: Optional[str] = None
    source: Optional[str] = None
    subject: Optional[str] = None
