#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDtbankActivityModifyModel(AlipayModel):
    activity_id: Optional[str] = None
    api_out_biz_no: Optional[str] = None
    modify_type: Optional[str] = None
    modify_value: Optional[str] = None
