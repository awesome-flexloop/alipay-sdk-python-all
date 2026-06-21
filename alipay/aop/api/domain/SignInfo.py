#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignInfo(AlipayModel):
    back_url: Optional[str] = None
    ext_info: Optional[str] = None
    inst_id: Optional[str] = None
    sign_product_id: Optional[str] = None
    signer_name: Optional[str] = None
    solution_code: Optional[str] = None
