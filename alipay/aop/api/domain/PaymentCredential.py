#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EncryptedPaymentCredential import EncryptedPaymentCredential
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentCredential(AlipayModel):
    expiration_timestamp: Optional[str] = None
    identifier: Optional[str] = None
    payment_credential_type: Optional[str] = None
    value: Optional[EncryptedPaymentCredential] = None
