#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementParams(AlipayModel):
    agreement_no: Optional[str] = None
    apply_token: Optional[str] = None
    auth_confirm_no: Optional[str] = None
    deduct_permission: Optional[str] = None
