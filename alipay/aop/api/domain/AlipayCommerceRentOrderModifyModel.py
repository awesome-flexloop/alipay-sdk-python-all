#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderModifyRentPlanInfo import OrderModifyRentPlanInfo
from alipay.aop.api.domain.RentOrderDeliveryInfoDTO import RentOrderDeliveryInfoDTO
from alipay.aop.api.domain.RentOrderReceiverAddressInfoDTO import RentOrderReceiverAddressInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderModifyModel(AlipayModel):
    address_info: Optional[RentOrderReceiverAddressInfoDTO] = None
    default_receiving_address: Optional[RentOrderReceiverAddressInfoDTO] = None
    delivery_info: Optional[RentOrderDeliveryInfoDTO] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    rent_plan_info: Optional[OrderModifyRentPlanInfo] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
