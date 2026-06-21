#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChinaMobileBody import ChinaMobileBody
from alipay.aop.api.domain.ChinaMobileHead import ChinaMobileHead
from alipay.aop.api.domain.ChinaMobileVoucher import ChinaMobileVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChinaMobileContractRoot(AlipayModel):
    body: Optional[ChinaMobileBody] = None
    head: Optional[ChinaMobileHead] = None
    voucher: Optional[ChinaMobileVoucher] = None
