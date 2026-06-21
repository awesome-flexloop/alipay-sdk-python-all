#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanarrangementQueryModel(AlipayModel):
    ip_role_id: Optional[str] = None
    loan_ar_no: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
