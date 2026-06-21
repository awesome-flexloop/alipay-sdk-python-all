#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactInfoKt(AlipayModel):
    email: Optional[str] = None
    id_card_no: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    tag: Optional[str] = None
    type: Optional[str] = None
