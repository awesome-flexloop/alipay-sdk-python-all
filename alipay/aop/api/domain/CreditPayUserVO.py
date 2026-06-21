#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayUserVO(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    site: Optional[str] = None
    site_open_id: Optional[str] = None
    site_user_id: Optional[str] = None
