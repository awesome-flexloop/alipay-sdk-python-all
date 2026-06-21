#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WitnessPrincipalDTO(AlipayModel):
    account_no: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
