#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTitleModel(AlipayModel):
    is_default: Optional[str] = None
    logon_id: Optional[str] = None
    open_bank_account: Optional[str] = None
    open_bank_name: Optional[str] = None
    open_id: Optional[str] = None
    tax_register_no: Optional[str] = None
    tele_phone_no: Optional[str] = None
    title_name: Optional[str] = None
    title_type: Optional[str] = None
    user_address: Optional[str] = None
    user_email: Optional[str] = None
    user_id: Optional[str] = None
    user_mobile: Optional[str] = None
