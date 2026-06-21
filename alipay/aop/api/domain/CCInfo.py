#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CCInfo(AlipayModel):
    address: Optional[str] = None
    cc_ext: Optional[str] = None
    cr_code: Optional[str] = None
    cr_desc: Optional[str] = None
    email: Optional[str] = None
    item_alias_name: Optional[str] = None
    item_desc: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[str] = None
    recipient_entity_name: Optional[str] = None
    recipient_name: Optional[str] = None
    recipient_phone: Optional[str] = None
    unit_price: Optional[str] = None
    zip_code: Optional[str] = None
