#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OfferObject import OfferObject
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibOfferSyncModel(AlipayModel):
    channel_id: Optional[str] = None
    display_app: Optional[OfferObject] = None
    operate_type: Optional[str] = None
