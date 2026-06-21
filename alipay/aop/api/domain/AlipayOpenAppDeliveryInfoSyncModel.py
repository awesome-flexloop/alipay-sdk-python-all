#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppDeliveryInfoSyncModel(AlipayModel):
    attrs: Optional[List[AppItemAttrVO]] = None
    delivery_id: Optional[str] = None
    delivery_name: Optional[str] = None
    delivery_type: Optional[str] = None
