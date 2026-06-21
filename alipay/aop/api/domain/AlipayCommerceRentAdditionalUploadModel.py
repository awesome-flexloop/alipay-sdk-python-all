#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FulfillmentAdditionalMediaInfo import FulfillmentAdditionalMediaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentAdditionalUploadModel(AlipayModel):
    fulfillment_additional_media_list: Optional[List[FulfillmentAdditionalMediaInfo]] = None
    order_id: Optional[str] = None
