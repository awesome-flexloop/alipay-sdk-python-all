#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallConsumeVoucher(AlipayModel):
    brand_name: Optional[str] = None
    source_camp: Optional[str] = None
    voucher_type: Optional[str] = None
    worth_value: Optional[str] = None
