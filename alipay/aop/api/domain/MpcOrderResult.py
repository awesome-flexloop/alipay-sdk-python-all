#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcOrderLineResult import MpcOrderLineResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcOrderResult(AlipayModel):
    create_date: Optional[str] = None
    logistics_status: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_line_list: Optional[List[MpcOrderLineResult]] = None
    order_status: Optional[str] = None
