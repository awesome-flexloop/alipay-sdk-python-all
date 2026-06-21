#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPayeeDTO(AlipayModel):
    alipay_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    bank_card_holder_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_id: Optional[str] = None
    bank_name: Optional[str] = None
    bill_account_type: Optional[str] = None
    payee_user_id: Optional[str] = None
