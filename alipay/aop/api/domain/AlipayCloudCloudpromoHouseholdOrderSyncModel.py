#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoHouseholdOrderSyncModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    main_order_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_stat: Optional[str] = None
    order_time: Optional[str] = None
    order_title: Optional[str] = None
    platform: Optional[str] = None
    pre_amount: Optional[str] = None
