#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryActivityContentInfo import DeliveryActivityContentInfo
from alipay.aop.api.domain.DeliveryDisplayInfo import DeliveryDisplayInfo
from alipay.aop.api.domain.DeliveryItemContentInfo import DeliveryItemContentInfo
from alipay.aop.api.domain.DeliveryMiniAppContentInfo import DeliveryMiniAppContentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryContentInfo(AlipayModel):
    delivery_activity_content: Optional[DeliveryActivityContentInfo] = None
    delivery_app_content: Optional[DeliveryMiniAppContentInfo] = None
    delivery_content_type: Optional[str] = None
    delivery_display_info: Optional[DeliveryDisplayInfo] = None
    delivery_item_content: Optional[DeliveryItemContentInfo] = None
