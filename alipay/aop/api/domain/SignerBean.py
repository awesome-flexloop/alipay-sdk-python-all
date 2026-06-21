#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Org import Org
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignerBean(AlipayModel):
    email: Optional[str] = None
    id_number: Optional[str] = None
    id_type: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    org: Optional[Org] = None
    third_party_user_id: Optional[str] = None
