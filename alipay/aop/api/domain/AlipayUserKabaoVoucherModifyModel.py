#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExchangeVoucherValueInfo import ExchangeVoucherValueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserKabaoVoucherModifyModel(AlipayModel):
    exchange_voucher_value_info: Optional[ExchangeVoucherValueInfo] = None
    instance_id: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
