#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WithdrawPrincipalDTO(AlipayModel):
    external_entity_id: Optional[str] = None
    partner_card_no: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
