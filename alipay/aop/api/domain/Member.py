#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Member(AlipayModel):
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    site: Optional[str] = None
    site_login_id: Optional[str] = None
    site_open_id: Optional[str] = None
    site_user_id: Optional[str] = None
    use_type: Optional[str] = None
