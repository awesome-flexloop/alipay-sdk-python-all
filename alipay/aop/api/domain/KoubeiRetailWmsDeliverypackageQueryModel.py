#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsDeliverypackageQueryModel(AlipayModel):
    express_code: Optional[str] = None
    notice_order_id: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    work_order_id: Optional[str] = None
