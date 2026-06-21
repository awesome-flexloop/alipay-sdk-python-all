#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeDepositVerifyApplyModel(AlipayModel):
    bank_card_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_code: Optional[str] = None
    callback_url: Optional[str] = None
    credit_code: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_cert_type: Optional[str] = None
    legal_person_name: Optional[str] = None
    member_id: Optional[str] = None
    mobile: Optional[str] = None
    request_no: Optional[str] = None
    scene: Optional[str] = None
