#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVPayerInfoDTO(AlipayModel):
    alipay_logon_id: Optional[str] = None
    payer_identity_card_number: Optional[str] = None
    payer_phone_number: Optional[str] = None
