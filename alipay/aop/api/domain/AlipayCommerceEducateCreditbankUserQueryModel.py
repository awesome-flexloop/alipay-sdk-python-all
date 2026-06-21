#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCreditbankUserQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
