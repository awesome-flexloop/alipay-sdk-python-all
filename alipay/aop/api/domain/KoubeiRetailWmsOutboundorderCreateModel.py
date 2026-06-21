#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.domain.OutboundOrder import OutboundOrder
from alipay.aop.api.domain.OutboundOrderLine import OutboundOrderLine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsOutboundorderCreateModel(AlipayModel):
    operate_context: Optional[OperateContext] = None
    order_lines: Optional[List[OutboundOrderLine]] = None
    outbound_order: Optional[OutboundOrder] = None
