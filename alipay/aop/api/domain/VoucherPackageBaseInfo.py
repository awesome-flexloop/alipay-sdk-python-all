#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPackageBaseInfo(AlipayModel):
    purchase_end_time: Optional[str] = None
    purchase_start_time: Optional[str] = None
    voucher_package_id: Optional[str] = None
    voucher_package_name: Optional[str] = None
    voucher_package_status: Optional[str] = None
    voucher_total_amount: Optional[str] = None
