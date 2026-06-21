#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsInboundorderConfirmModel(AlipayModel):
    inbound_order_id: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    remark: Optional[str] = None
    status: Optional[str] = None
