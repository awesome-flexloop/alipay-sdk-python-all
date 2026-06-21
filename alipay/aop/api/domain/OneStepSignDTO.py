#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OneStepSignDTO(AlipayModel):
    biz_accept_voucher_id: Optional[str] = None
    contract_code: Optional[str] = None
    contract_sign_type: Optional[str] = None
    sign_instant_id: Optional[str] = None
