#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignatoryInfoMap(AlipayModel):
    app_desens_display_name: Optional[str] = None
    avatar: Optional[str] = None
    binded_mobile: Optional[str] = None
    cert_no: Optional[str] = None
    customer_id: Optional[str] = None
    email: Optional[str] = None
    is_certified: Optional[str] = None
    logon_id: Optional[str] = None
    nick_name: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    user_type: Optional[str] = None
