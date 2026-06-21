#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationPromokernelPrizeReceiveModel(AlipayModel):
    alipay_user_unique_identifier: Optional[str] = None
    camp_id: Optional[str] = None
    receive_order_ids: Optional[str] = None
