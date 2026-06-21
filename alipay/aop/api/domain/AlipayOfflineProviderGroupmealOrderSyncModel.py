#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderBusinessInfo import OrderBusinessInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderGroupmealOrderSyncModel(AlipayModel):
    account_id: Optional[str] = None
    amount: Optional[str] = None
    device_sn: Optional[str] = None
    discount_amount: Optional[str] = None
    enterprise_id: Optional[str] = None
    good_name: Optional[str] = None
    isv_pid: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    merchant_order_status: Optional[str] = None
    merchant_pid: Optional[str] = None
    merchant_recharge_link_page: Optional[str] = None
    open_id: Optional[str] = None
    order_business_info: Optional[OrderBusinessInfo] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    org_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[str] = None
    payment_type: Optional[str] = None
    payment_voucher: Optional[str] = None
    tiny_app_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
