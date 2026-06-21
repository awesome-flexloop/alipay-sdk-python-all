#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainFactoringAfterloaninfoSaveModel(AlipayModel):
    activate_state: Optional[str] = None
    activate_time: Optional[str] = None
    biz_order_no: Optional[str] = None
    buyer_alipay_id: Optional[str] = None
    equipment_name: Optional[str] = None
    equipment_no: Optional[str] = None
    ext_data: Optional[str] = None
    invoice_number: Optional[str] = None
    logistics_order_no: Optional[str] = None
    order_status: Optional[str] = None
    out_order_no: Optional[str] = None
    preauth_freeze_time: Optional[str] = None
    seller_login_id: Optional[str] = None
    store_name: Optional[str] = None
    store_no: Optional[str] = None
    term: Optional[str] = None
    total_amount: Optional[str] = None
