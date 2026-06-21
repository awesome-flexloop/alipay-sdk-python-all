#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotAccountbindingCreateModel(AlipayModel):
    protocol_supplier_id: Optional[str] = None
    protocol_user_id: Optional[str] = None
    protocol_user_name: Optional[str] = None
    user_id: Optional[str] = None
