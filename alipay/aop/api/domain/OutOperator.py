#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutOperator(AlipayModel):
    authed_role_codes: Optional[str] = None
    contact_email: Optional[str] = None
    logon_name: Optional[str] = None
    operator_id: Optional[str] = None
    owner_id: Optional[str] = None
