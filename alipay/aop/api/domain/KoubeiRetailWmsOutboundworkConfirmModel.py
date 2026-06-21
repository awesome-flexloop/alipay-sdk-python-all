#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsOutboundworkConfirmModel(AlipayModel):
    operate_context: Optional[OperateContext] = None
    outbound_work_id: Optional[str] = None
    remark: Optional[str] = None
