#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppSecurityExt(AlipayModel):
    alipay_public_key: Optional[str] = None
    biz_id: Optional[str] = None
    cert_sn: Optional[str] = None
    partner_private_key: Optional[str] = None
    partner_public_key: Optional[str] = None
    public_key_source: Optional[str] = None
    signature_type: Optional[str] = None
