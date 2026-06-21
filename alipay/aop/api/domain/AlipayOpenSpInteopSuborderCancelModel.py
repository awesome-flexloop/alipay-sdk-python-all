#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopSuborderCancelModel(AlipayModel):
    cancel_reason: Optional[str] = None
    inteop_order_no: Optional[str] = None
    sub_order_no: Optional[str] = None
