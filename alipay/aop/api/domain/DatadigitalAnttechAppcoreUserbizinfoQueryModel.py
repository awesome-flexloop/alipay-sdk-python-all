#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechAppcoreUserbizinfoQueryModel(AlipayModel):
    company_uscc: Optional[str] = None
    open_id: Optional[str] = None
    phone_number: Optional[str] = None
    query_type: Optional[str] = None
    resident_id: Optional[str] = None
    user_id: Optional[str] = None
