#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemFixVoucherInfo import AppItemFixVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherDeductInfo(AlipayModel):
    app_item_fix_voucher_info: Optional[AppItemFixVoucherInfo] = None
    promo_type: Optional[str] = None
