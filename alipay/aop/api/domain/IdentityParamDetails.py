#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdentityParamDetails(AlipayModel):
    cert_no: Optional[str] = None
    identity_hash: Optional[str] = None
    sign_open_id: Optional[str] = None
    sign_user_id: Optional[str] = None
    user_name: Optional[str] = None
