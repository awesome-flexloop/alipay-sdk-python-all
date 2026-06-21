#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGamecenterGamerightsConsultModel(AlipayModel):
    consult_right_num: Optional[str] = None
    consult_right_type: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
