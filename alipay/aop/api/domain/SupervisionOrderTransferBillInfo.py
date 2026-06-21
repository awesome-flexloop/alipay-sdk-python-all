#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupervisionOrderTransferBillInfo(AlipayModel):
    account_no: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    currency: Optional[str] = None
    out_flow_id: Optional[str] = None
    relation_out_order_no: Optional[str] = None
    transfer_scene: Optional[str] = None
    transfer_status: Optional[str] = None
    transfer_time: Optional[str] = None
