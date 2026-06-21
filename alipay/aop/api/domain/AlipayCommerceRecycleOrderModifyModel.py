#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleAuctionDeliveryInfoVO import RecycleAuctionDeliveryInfoVO
from alipay.aop.api.domain.RecycleModifyAddressInfo import RecycleModifyAddressInfo
from alipay.aop.api.domain.RecycleSendContactInfo import RecycleSendContactInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderModifyModel(AlipayModel):
    address_info: Optional[RecycleModifyAddressInfo] = None
    auction_delivery_info: Optional[RecycleAuctionDeliveryInfoVO] = None
    modify_reason: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    send_order_contact_info: Optional[RecycleSendContactInfo] = None
    user_id: Optional[str] = None
