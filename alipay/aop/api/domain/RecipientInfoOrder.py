#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecipientInfoOrder(AlipayModel):
    detail_address: Optional[str] = None
    email: Optional[str] = None
    ip_role_id: Optional[str] = None
    name: Optional[str] = None
    telephone: Optional[str] = None
