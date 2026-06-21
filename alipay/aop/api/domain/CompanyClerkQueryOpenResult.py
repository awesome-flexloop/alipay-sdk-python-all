#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyClerkQueryOpenResult(AlipayModel):
    clerk_name: Optional[str] = None
    clerk_phone: Optional[str] = None
    clerk_role: Optional[str] = None
    clerk_status: Optional[str] = None
    company_clerk_id: Optional[str] = None
    out_clerk_id: Optional[str] = None
