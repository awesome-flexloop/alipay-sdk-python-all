#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPhoneInfo(AlipayModel):
    busi_id: Optional[str] = None
    busi_level: Optional[str] = None
    busi_name: Optional[str] = None
    busi_type: Optional[str] = None
    contace_mobile_no: Optional[str] = None
    due_date: Optional[str] = None
    first_month_price: Optional[str] = None
    installment_numbers: Optional[str] = None
    isp_abbr_cn: Optional[str] = None
    isp_order_no: Optional[str] = None
    item_name: Optional[str] = None
    max_amount_per_installment: Optional[str] = None
    overdue_days: Optional[str] = None
    pay_date: Optional[str] = None
    pre_busi_level: Optional[str] = None
    province: Optional[str] = None
    province_bill_date: Optional[str] = None
    require_month_count: Optional[str] = None
    service_mobile: Optional[str] = None
    spu_id: Optional[str] = None
    total_bonus: Optional[str] = None
