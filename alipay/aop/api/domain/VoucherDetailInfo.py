#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ForbbidenTime import ForbbidenTime
from alipay.aop.api.domain.UseTime import UseTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDetailInfo(AlipayModel):
    asset_id: Optional[str] = None
    effect_time: Optional[str] = None
    ext_info: Optional[str] = None
    forbbiden_time: Optional[ForbbidenTime] = None
    invalid_time: Optional[str] = None
    sku_codes: Optional[str] = None
    time_rules: Optional[List[UseTime]] = None
    use_condition: Optional[str] = None
    voucher_desc: Optional[str] = None
    voucher_type: Optional[str] = None
