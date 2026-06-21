#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTitleOpenModel(AlipayModel):
    payer_address_tel: Optional[str] = None
    payer_bank_name_account: Optional[str] = None
    payer_register_no: Optional[str] = None
    title_name: Optional[str] = None
