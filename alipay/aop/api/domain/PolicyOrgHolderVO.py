#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PolicyOrgHolderVO(AlipayModel):
    cert_type: Optional[str] = None
    contact_name: Optional[str] = None
    credit_code: Optional[str] = None
    email: Optional[str] = None
    license_no: Optional[str] = None
    name: Optional[str] = None
    org_code: Optional[str] = None
    phone_no: Optional[str] = None
