#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemFixQueryVoucherInfo import AppItemFixQueryVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQueryDeductInfo(AlipayModel):
    app_item_fix_voucher_info: Optional[AppItemFixQueryVoucherInfo] = None
    promo_type: Optional[str] = None
