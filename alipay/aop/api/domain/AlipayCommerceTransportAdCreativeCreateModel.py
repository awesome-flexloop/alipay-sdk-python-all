#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdCreative import AdCreative
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAdCreativeCreateModel(AlipayModel):
    ad_creative: Optional[AdCreative] = None
    ad_user_id: Optional[str] = None
