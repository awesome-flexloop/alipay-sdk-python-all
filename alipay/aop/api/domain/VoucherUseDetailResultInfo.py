#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseDetailResultInfo(AlipayModel):
    voucher_max_un_use_times: Optional[str] = None
