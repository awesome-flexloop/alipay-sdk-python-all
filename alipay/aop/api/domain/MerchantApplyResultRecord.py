#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantApplyResultRecord(AlipayModel):
    prod_name: Optional[str] = None
    prop_input_key: Optional[str] = None
    result_msg: Optional[str] = None
    result_status: Optional[str] = None
    result_type: Optional[str] = None
