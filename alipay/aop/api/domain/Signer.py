#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Signer(AlipayModel):
    email: Optional[str] = None
    id_number: Optional[str] = None
    id_type: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    user_id: Optional[str] = None
