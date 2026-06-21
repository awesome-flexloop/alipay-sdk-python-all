#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignResult(AlipayModel):
    cert_sign_url: Optional[str] = None
    encrypt_sign_cert_no: Optional[str] = None
    sign_cert_name: Optional[str] = None
    sign_cert_no: Optional[str] = None
    sign_url: Optional[str] = None
    sign_user_id: Optional[str] = None
