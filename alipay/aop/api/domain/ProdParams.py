#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProdParams(AlipayModel):
    auth_biz_params: Optional[str] = None
    pay_operation_info: Optional[str] = None
    pre_consult_id: Optional[str] = None
