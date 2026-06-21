#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPaymentMethodOrder(AlipayModel):
    account_name: Optional[str] = None
    account_number: Optional[str] = None
    account_type: Optional[str] = None
    bank_address: Optional[str] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    bic: Optional[str] = None
    branch_code: Optional[str] = None
    branch_name: Optional[str] = None
    cnaps_code: Optional[str] = None
    currency: Optional[str] = None
    iban: Optional[str] = None
    main_bank_bame: Optional[str] = None
    sub_bank_name: Optional[str] = None
    swift_code: Optional[str] = None
