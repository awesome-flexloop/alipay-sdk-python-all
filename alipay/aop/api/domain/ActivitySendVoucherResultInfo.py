#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivitySendVoucherResultInfo(AlipayModel):
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    result: Optional[str] = None
    retry: Optional[str] = None
    voucher_code: Optional[str] = None
