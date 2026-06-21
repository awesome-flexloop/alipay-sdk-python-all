#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IcInboundSeatEventModel import IcInboundSeatEventModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolSeateventUploadModel(AlipayModel):
    channel_type: Optional[str] = None
    ic_inbound_seat_event_payload: Optional[IcInboundSeatEventModel] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    service_uniq_code: Optional[str] = None
