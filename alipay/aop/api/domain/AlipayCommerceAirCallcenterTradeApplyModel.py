#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CallCenterTradeApplyParams import CallCenterTradeApplyParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAirCallcenterTradeApplyModel(AlipayModel):
    amount_detail: Optional[str] = None
    channel: Optional[str] = None
    interface_version: Optional[str] = None
    op_code: Optional[str] = None
    order_detail: Optional[str] = None
    scene_code: Optional[str] = None
    target_id: Optional[str] = None
    target_id_type: Optional[str] = None
    trade_apply_params: Optional[CallCenterTradeApplyParams] = None
