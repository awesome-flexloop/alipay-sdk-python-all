#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlimamaPrincipalExtendInfo(AlipayModel):
    principal_define_name: Optional[str] = None
    second_email: Optional[str] = None
    second_oid: Optional[str] = None
    seller_id: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    store_type: Optional[str] = None
