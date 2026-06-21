#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizeCheckRule(AlipayModel):
    enterprise_cert_no: Optional[str] = None
    partner_user_type_limit: Optional[str] = None
    principal_user_type_limit: Optional[str] = None
