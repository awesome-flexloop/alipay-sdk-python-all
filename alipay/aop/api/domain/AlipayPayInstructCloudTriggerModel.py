#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayInstructCloudTriggerModel(AlipayModel):
    amount: Optional[str] = None
    bpaas_ipc_timeout: Optional[str] = None
    cashier_type: Optional[str] = None
    operate_type: Optional[str] = None
    page: Optional[str] = None
    pos_id: Optional[str] = None
    trade_no: Optional[str] = None
