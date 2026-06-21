#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdatedAuthenticationDetails(AlipayModel):
    authentication_mechanisms: Optional[str] = None
    nonce: Optional[str] = None
    partial_transaction_details_signature: Optional[str] = None
    pin_format: Optional[str] = None
    signing_key_material: Optional[str] = None
