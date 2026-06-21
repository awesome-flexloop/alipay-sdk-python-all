#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizResData(AlipayModel):
    biz_amount: Optional[str] = None
    biz_date: Optional[str] = None
    biz_no: Optional[str] = None
    biz_user_id: Optional[str] = None
