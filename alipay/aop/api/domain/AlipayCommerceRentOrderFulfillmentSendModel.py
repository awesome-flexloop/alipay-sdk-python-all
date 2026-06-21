#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FulfillmentDeliveryInfo import FulfillmentDeliveryInfo
from alipay.aop.api.domain.FulfillmentDeviceInfo import FulfillmentDeviceInfo
from alipay.aop.api.domain.FulfillmentMediaInfo import FulfillmentMediaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderFulfillmentSendModel(AlipayModel):
    additional_media_list: Optional[List[FulfillmentMediaInfo]] = None
    delivery_list: Optional[List[FulfillmentDeliveryInfo]] = None
    device_list: Optional[List[FulfillmentDeviceInfo]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    ship_done_time: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
