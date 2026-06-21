#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactUserInfo(AlipayModel):
    auth_file: Optional[str] = None
    cert_image: Optional[str] = None
    cert_image_back: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
