#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentItemPdfInfo(AlipayModel):
    item_ids: Optional[str] = None
    link: Optional[str] = None
