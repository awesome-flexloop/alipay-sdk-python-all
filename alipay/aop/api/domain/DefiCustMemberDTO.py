#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DefiCustMemberDTO(AlipayModel):
    auth_status: Optional[str] = None
    company_cert_no: Optional[str] = None
    company_cert_type: Optional[str] = None
    company_name: Optional[str] = None
    id_map: Optional[str] = None
    member_email: Optional[str] = None
    member_id: Optional[str] = None
    role_types: Optional[str] = None
    status: Optional[str] = None
