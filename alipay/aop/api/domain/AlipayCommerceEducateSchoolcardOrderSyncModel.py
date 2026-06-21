#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GoodsOrder import GoodsOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolcardOrderSyncModel(AlipayModel):
    actual_amount: Optional[str] = None
    applet_app_id: Optional[str] = None
    card_balance: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    create_time: Optional[str] = None
    discount_amount: Optional[str] = None
    goods_orders: Optional[GoodsOrder] = None
    merchant_name: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_status: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_address: Optional[str] = None
    pay_mode: Optional[str] = None
    rake_back_pid: Optional[str] = None
    school_id: Optional[str] = None
    school_pid: Optional[str] = None
    service_provider_name: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
