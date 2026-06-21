#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryCustomerByBdWorkNoRequest(AlipayModel):
    bd_work_no: Optional[str] = None
    cid: Optional[str] = None
    customer_name: Optional[str] = None
