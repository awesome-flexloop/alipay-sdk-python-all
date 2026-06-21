#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NetFlowOfferInfo import NetFlowOfferInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NetFlowDeviceOfferInfoResponse(AlipayModel):
    card_status: Optional[str] = None
    expire_time: Optional[str] = None
    net_flow_offer_info_list: Optional[NetFlowOfferInfo] = None
    offer_amount: Optional[str] = None
    offer_url: Optional[str] = None
