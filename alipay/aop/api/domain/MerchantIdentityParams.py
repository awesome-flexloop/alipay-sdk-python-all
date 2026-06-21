#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantIdentityParams(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    smid: Optional[str] = None
    smid_source_pid: Optional[str] = None
