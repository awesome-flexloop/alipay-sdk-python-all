#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherTermInfo import VoucherTermInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherModifyInfo(AlipayModel):
    suitable_shops: Optional[str] = None
    voucher_desc: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_terms: Optional[List[VoucherTermInfo]] = None
