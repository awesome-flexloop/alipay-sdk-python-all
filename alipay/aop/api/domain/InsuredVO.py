#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuredVO(AlipayModel):
    birthday: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    gender: Optional[str] = None
    name: Optional[str] = None
    phone_no: Optional[str] = None
    relation_to_ph: Optional[str] = None
    sub_order_no: Optional[str] = None
