#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherDetailInfoDTO import VoucherDetailInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInfoVO(AlipayModel):
    apple_iap_api: Optional[str] = None
    pay_channels: Optional[str] = None
    pay_time: Optional[str] = None
    transaction_id: Optional[str] = None
    voucher_detail_list: Optional[List[VoucherDetailInfoDTO]] = None
