#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateAuthenticateCampuscardDeleteModel(AlipayModel):
    card_number: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    school_stdcode: Optional[str] = None
    user_name: Optional[str] = None
