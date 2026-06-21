#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherPackageBaseInfo import VoucherPackageBaseInfo
from alipay.aop.api.domain.VoucherPackageSalesLiteInfo import VoucherPackageSalesLiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPackageInfo(AlipayModel):
    voucher_package_base_info: Optional[VoucherPackageBaseInfo] = None
    voucher_package_sales_lite_info: Optional[VoucherPackageSalesLiteInfo] = None
