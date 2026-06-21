#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderStatusSyncCancelInfoDTO import OrderStatusSyncCancelInfoDTO
from alipay.aop.api.domain.OrderStatusSyncConfirmationInfoDTO import OrderStatusSyncConfirmationInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelOrderstatusSyncModel(AlipayModel):
    alipay_hotel_order_id: Optional[str] = None
    biz_time: Optional[str] = None
    cancel_info: Optional[OrderStatusSyncCancelInfoDTO] = None
    confirmation_info: Optional[OrderStatusSyncConfirmationInfoDTO] = None
    open_id: Optional[str] = None
    outer_order_id: Optional[str] = None
    status: Optional[str] = None
