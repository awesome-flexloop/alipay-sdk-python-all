#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourUserinfoQueryModel(AlipayModel):
    code_token: Optional[str] = None
    identity_type_list: Optional[str] = None
    open_id: Optional[str] = None
    scenic_id: Optional[str] = None
    user_id: Optional[str] = None
