#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitCodeInfoDTO(AlipayModel):
    secret_voucher_file_key: Optional[str] = None
    secret_voucher_general_code: Optional[str] = None
    secret_voucher_style: Optional[str] = None
    secret_voucher_type: Optional[str] = None
