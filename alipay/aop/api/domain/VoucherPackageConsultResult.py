#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPackageConsultResult(AlipayModel):
    consult_result_code: Optional[str] = None
    voucher_package_id: Optional[str] = None
