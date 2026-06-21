#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntarchiveCustrelationCloseModel(AlipayModel):
    close_date: Optional[str] = None
    cust_id: Optional[str] = None
