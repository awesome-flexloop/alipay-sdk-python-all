#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskVoucherInfo(AlipayModel):
    shop_voucher_sales_amount: Optional[str] = None
    voucher_denomination: Optional[str] = None
    voucher_icon_url: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_sales_amount: Optional[str] = None
    voucher_template_id: Optional[str] = None
    voucher_usage_threshold: Optional[str] = None
