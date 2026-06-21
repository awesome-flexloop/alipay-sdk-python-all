#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserBankcardBindModel(AlipayModel):
    account_name: Optional[str] = None
    admin_type: Optional[str] = None
    admin_user_id: Optional[str] = None
    bankcard_no: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    fip_code: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    purpose: Optional[str] = None
    request_id: Optional[str] = None
