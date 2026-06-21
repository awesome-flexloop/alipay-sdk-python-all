#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YxContactInfo(AlipayModel):
    contact_name: Optional[str] = None
    data_id: Optional[str] = None
    default_contact: Optional[str] = None
    mobile_phone: Optional[str] = None
    position: Optional[str] = None
