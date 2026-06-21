#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InboundOrder import InboundOrder
from alipay.aop.api.domain.InboundOrderLine import InboundOrderLine
from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsInboundorderCreateModel(AlipayModel):
    inbound_order: Optional[InboundOrder] = None
    operate_context: Optional[OperateContext] = None
    order_lines: Optional[List[InboundOrderLine]] = None
