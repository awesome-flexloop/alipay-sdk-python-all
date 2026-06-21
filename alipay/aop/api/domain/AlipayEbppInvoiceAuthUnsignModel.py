#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceAuthUnsignModel(AlipayModel):
    authorization_type: Optional[str] = None
    extend_fields: Optional[str] = None
    m_short_name: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
