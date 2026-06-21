#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWaybillOperationConfirmModel(AlipayModel):
    channel: Optional[str] = None
    channel_waybill_operation_scope: Optional[str] = None
    identity_tag: Optional[str] = None
    identity_type: Optional[str] = None
    lbx: Optional[str] = None
    logistics_code: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    outbiz_order_id: Optional[str] = None
    user_id: Optional[str] = None
    waybill_no: Optional[str] = None
