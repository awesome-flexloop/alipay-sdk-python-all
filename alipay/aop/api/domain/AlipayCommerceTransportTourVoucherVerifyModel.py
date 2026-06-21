#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherVerifyInfo import VoucherVerifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourVoucherVerifyModel(AlipayModel):
    ant_shop_id: Optional[str] = None
    open_id: Optional[str] = None
    operate_serial_id: Optional[str] = None
    operate_time: Optional[str] = None
    order_id: Optional[str] = None
    user_id: Optional[str] = None
    voucher_verify_info: Optional[VoucherVerifyInfo] = None
