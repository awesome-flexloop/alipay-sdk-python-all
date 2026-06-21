#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTitleQueryOpenModel(AlipayModel):
    open_id: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_account: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_register_no: Optional[str] = None
    payer_tel: Optional[str] = None
    title_name: Optional[str] = None
    user_id: Optional[str] = None
