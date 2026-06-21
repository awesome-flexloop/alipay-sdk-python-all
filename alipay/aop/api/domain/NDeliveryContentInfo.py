#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NDeliveryAppContent import NDeliveryAppContent
from alipay.aop.api.domain.NDeliveryDisplayInfo import NDeliveryDisplayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryContentInfo(AlipayModel):
    n_delivery_app_content: Optional[NDeliveryAppContent] = None
    n_delivery_content_type: Optional[str] = None
    n_delivery_display_info: Optional[NDeliveryDisplayInfo] = None
