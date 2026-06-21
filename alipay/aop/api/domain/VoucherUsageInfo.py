#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUsageInfo(AlipayModel):
    goto_use_url: Optional[str] = None
    use_record_url: Optional[str] = None
