#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MsgDataParam import MsgDataParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalImInfoSyncModel(AlipayModel):
    fulfillment_id: Optional[str] = None
    msg_data: Optional[MsgDataParam] = None
    open_id: Optional[str] = None
    trade_order_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
