#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcfBankAccountInfo(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_name: Optional[str] = None
    country: Optional[str] = None
    recon_inst: Optional[str] = None
    swift_code: Optional[str] = None
