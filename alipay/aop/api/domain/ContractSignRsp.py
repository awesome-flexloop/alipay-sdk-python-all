#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractSignRsp(AlipayModel):
    open_id: Optional[str] = None
    sign_url: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
