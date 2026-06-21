#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertFields(AlipayModel):
    address: Optional[str] = None
    birth: Optional[str] = None
    certno: Optional[str] = None
    expires: Optional[str] = None
    expiresend: Optional[str] = None
    expiresstart: Optional[str] = None
    issuingauthority: Optional[str] = None
    name: Optional[str] = None
    number: Optional[str] = None
    race: Optional[str] = None
    renewalnum: Optional[str] = None
    sex: Optional[str] = None
