#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrincipalPartyInfo(AlipayModel):
    principal_account_no: Optional[str] = None
    principal_cert_no: Optional[str] = None
    principal_name: Optional[str] = None
