#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdCtidVerifyModel(AlipayModel):
    id_number: Optional[str] = None
    identify_model: Optional[str] = None
    picture: Optional[str] = None
    user_name: Optional[str] = None
