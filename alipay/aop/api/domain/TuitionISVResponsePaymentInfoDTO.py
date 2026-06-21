#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVResponsePaymentInfoDTO(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    amount: Optional[TuitionMoneyDTO] = None
    bank_code: Optional[str] = None
    certificate_list: Optional[str] = None
    country: Optional[str] = None
    deadline: Optional[str] = None
    payer_identity_card_number: Optional[str] = None
    payer_phone_number: Optional[str] = None
    post_script: Optional[str] = None
    school_name: Optional[str] = None
    swift_code: Optional[str] = None
